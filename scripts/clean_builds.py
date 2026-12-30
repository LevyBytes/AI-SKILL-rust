#!/usr/bin/env python3
"""List what Rust builds left on the disk, and delete the parts you choose.

Usage:
  python clean_builds.py                               what the project in this folder has built
  python clean_builds.py list FOLDER...                every build folder in these folders, with all of its parts
  python clean_builds.py list FOLDER --part debug,release --save builds.txt
  python clean_builds.py delete --from builds.txt      the folders that this list names
  python clean_builds.py delete FOLDER/target/debug    exactly this part

Parts: debug, release or any other profile, incremental, doc, package, cargo-timings, tmp, flycheck, rust-check,
revert-check. "all" stands for every part but tmp, which a project's own tests fill. Without --part it is debug.

Listing changes nothing. Deleting takes only parts you name, one by one or in a saved list; a search never deletes. It names
each file just before it deletes it, keeps a progress line below, and stops at once when you press any key. Where nobody
can press a key it refuses. What Cargo did not make stays, and so does a part that Cargo or a running program uses. An emptied
profile folder stays with Cargo's lock files, because a build may be waiting for them.

Exit status 0 means done, 1 that something you named is still there, 2 that nothing was done, 3 that you stopped it.
"""
from __future__ import annotations

import argparse
import contextlib
import errno
import functools
import os
import queue
import shlex
import shutil
import stat
import sys
import threading
import time
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the skill's folder
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_output as output  # noqa: E402
import cargo_runs as cargo  # noqa: E402
from build_output import shown  # noqa: E402
from live_terminal import Progress, Screen, ScreenGone, Stop, size_text  # noqa: E402

if output.WINDOWS:
    import msvcrt

DAY = 86400
PROFILES = {"dev": "debug", "test": "debug", "bench": "release"}  # profiles that Cargo keeps under another name
READERS = min(4, os.cpu_count() or 1)
FEW = 3  # so many folders fit in a command; more go into a list
TRIES = 10  # for a file that a virus scanner or an indexer has open for a moment
SWAPPED = "a link has taken the place of this folder or of one above it"


class Refusal(ValueError):
    """The request cannot be carried out; the message says why. Nothing was deleted."""


class Stopped(Exception):
    """Someone stopped the script."""


def parser():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    commands = p.add_subparsers(dest="command", metavar="COMMAND")
    show = commands.add_parser("list", help="show build folders and their parts; changes nothing", allow_abbrev=False)
    show.add_argument("folders", nargs="*", metavar="FOLDER", help="where to look; default: this folder")
    show.add_argument("--part", action="append", default=[], metavar="NAMES",
                      help="the parts to choose, with commas between them; default: debug")
    show.add_argument("--exclude", action="append", default=[], metavar="FOLDER", help="a folder to leave out; repeatable")
    show.add_argument("--save", type=Path, metavar="FILE", help="write the chosen folders to a new file for delete --from")
    remove = commands.add_parser("delete", help="delete the parts you name", allow_abbrev=False)
    remove.add_argument("parts", nargs="*", metavar="FOLDER", help="a part of a build folder, such as target/debug")
    remove.add_argument("--from", dest="list", type=Path, metavar="FILE", help="a list that --save wrote")
    for command in (show, remove):
        command.add_argument("--plain", action="store_true", help="no progress line and no color")
    return p


def plural(count, word):
    return f"{count:,} {word}{'s' * (count != 1)}"


def age(moment):
    past = max(0.0, time.time() - moment)
    if not moment:
        return "empty"
    for unit, word in ((DAY, "day"), (3600, "hour")):
        if past >= unit:
            return f"{plural(int(past // unit), word)} ago"
    return f"{plural(int(past // 60), 'minute')} ago" if past >= 60 else "just now"


def listed(names):
    return ", ".join(names[:6]) + (f" and {len(names) - 6} more" if len(names) > 6 else "")


def folder(text):
    path = output.extended(os.path.expanduser(text))
    if not os.path.isdir(path):
        raise Refusal(f"{shown(path)} is not a folder")
    return path


def named_by_cargo(project, say):
    """Where Cargo puts what this project builds. That can be a folder outside the project."""
    if not os.path.isfile(os.path.join(project, "Cargo.toml")):
        return []
    try:
        about = cargo.metadata(Path(shown(project)), "--no-deps")
    except (cargo.Refusal, OSError) as error:
        say(f"note: cargo did not say where this project builds, so only its folder was searched: {str(error).splitlines()[0]}")
        return []
    paths = (about.get(key) for key in ("target_directory", "build_directory"))
    return [output.extended(p) for p in dict.fromkeys(paths) if p and os.path.isdir(p)]


def find_builds(roots, excluded, screen, say):
    unread, builds, visited = [], {}, 0

    def visit(path):
        nonlocal visited
        visited += 1
        screen.status(f"searching: {plural(visited, 'folder')}, {len(builds)} with Rust builds  {shown(path)}")

    for root in dict.fromkeys(roots):
        for place in dict.fromkeys([root, *named_by_cargo(root, say)]):
            for build in output.search(place, excluded, visit, unread):
                builds.setdefault(os.path.normcase(build), build)
    screen.clear()
    return sorted(builds.values()), unread


def read_all(parts, screen, stop=None):
    """What each part holds, read by several threads at once, because the disk answers faster that way."""
    running, seen, halted, answers, todo = output.running_programs(), [0], [], {}, queue.SimpleQueue()
    for item in enumerate(parts):
        todo.put(item)

    def step():
        seen[0] += 1
        if halted:
            raise Stopped

    def work():
        with contextlib.suppress(queue.Empty):
            while not halted:
                number, part = todo.get_nowait()
                try:
                    answers[number] = output.Reader(step, running).read(part)
                except Exception as error:
                    answers[number] = error

    # As daemons, because Python waits at its end for every other thread, also for one whose disk never answers.
    readers = [threading.Thread(target=work, daemon=True) for _ in parts[:READERS]]
    try:
        for reader in readers:
            reader.start()
        left = readers
        while left:
            left[0].join(0.1)
            left = [r for r in left if r.is_alive()]
            screen.status(f"reading: {len(answers)} of {plural(len(parts), 'part')}, {plural(seen[0], 'name')}")
            if stop and stop():
                raise Stopped
    finally:
        halted.append(True)
        screen.clear()
    contents = [answers[number] for number in range(len(parts))]
    for content in contents:
        if isinstance(content, Exception):
            raise content
    for part, content in zip(parts, contents):  # one after the other: parts of one build folder share their locks
        if reason := output.out_of_sight(part.path) or output.in_use(part):
            for c in (content, content.inner):
                if c:
                    c.problems.insert(0, reason)
    return contents


def part_names(given):
    names = [n.strip() for text in given or ["debug"] for n in text.split(",") if n.strip()]
    return list(dict.fromkeys(PROFILES.get(n, n) for n in names))


def is_chosen(part, names):
    return part.kind in names or "all" in names and part.kind not in ("tmp", "incremental")


class Build:
    """One build folder of a listing."""

    def __init__(self, path):
        self.path = path
        parts, self.others = output.look_into(path)
        self.parts = [p for p in parts if not (p.is_profile and output.is_empty(p.path))]  # not what a deletion has emptied
        self.whole = [p for p in self.parts if p.kind != "incremental"]
        self.contents = {}

    def rows(self, names):
        """The parts, the largest first, each incremental folder below its profile: part, content, chosen."""
        for part in sorted(self.whole, key=lambda p: -self.contents[p.path].size):
            content, chosen = self.contents[part.path], is_chosen(part, names)
            yield part, content, chosen
            for inner in self.parts:
                if inner.kind == "incremental" and inner.guards == [part.path] and content.inner and content.inner.files:
                    yield inner, content.inner, not chosen and is_chosen(inner, names)


def show_builds(builds, names, say):
    """Print every build folder. Returns the chosen parts, each with its content."""
    chosen, places = [], {b.path for b in builds}
    for build in builds:
        say()
        say(shown(build.path))
        for part, content, wanted in build.rows(names):
            inner = part.kind == "incremental"
            mark = " " if not wanted else "!" if content.problems else "*"
            name = "  incremental" if inner else part.name
            row = f"  {mark} {name:36} {size_text(content.size):>10} {len(content.files):>9,} files  {age(content.newest)}"
            if content.programs and part.kind != "debug":
                row += f"  programs: {listed(content.programs)}"
            if part.kind == "tmp":
                row += "  filled by the project's tests"
            say(row)
            if wanted:
                chosen.append((part, content))
            if not inner:
                if content.kept:
                    say(f"      stays, not made by Cargo: {sized(content.kept, part.path)}")
                for problem in content.problems[:3]:
                    say(f"      cannot go now: {problem}")
        others = [(p, size) for p in build.others if p not in places and (size := output.size_of(p))]
        if others:
            say(f"      not made by Cargo: {sized(others, build.path)}")
    return chosen


def sized(items, folder):
    """The largest items first, by their paths in the folder."""
    items = sorted(items, key=lambda item: -item[1])
    return listed([f"{os.path.relpath(path, folder).replace(os.sep, '/')} ({size_text(size)})" for path, size in items])


def list_builds(a):
    def say(text=""):
        screen.clear()
        page.line(text)

    page, screen = Screen(plain=True), Screen(sys.stderr, a.plain)
    names = part_names(a.part)
    if a.save and a.save.exists():
        raise Refusal(f"{a.save} exists already, and may hold your changes; give another name")
    if a.save and not a.save.resolve().parent.is_dir():
        raise Refusal(f"{a.save.resolve().parent} is not a folder, so the list cannot be saved in it")
    roots = [folder(text) for text in a.folders or ["."]]
    paths, unread = find_builds(roots, [output.extended(os.path.expanduser(x)) for x in a.exclude], screen, say)
    builds = [b for b in map(Build, paths) if b.parts]
    where = listed([shown(r) for r in roots])
    if not builds:
        say(f"no Rust build output in {where}")
    parts = [p for b in builds for p in b.whole]
    contents = dict(zip([p.path for p in parts], read_all(parts, screen)))
    for build in builds:
        build.contents = contents
    builds.sort(key=lambda b: -sum(contents[p.path].size for p in b.whole))
    chosen = show_builds(builds, names, say)
    if builds:
        everything = sum(contents[p.path].size for p in parts)
        say(f"\n{plural(len(builds), 'build folder')} in {where}: {size_text(everything)}")
        kinds = {p.kind for b in builds for p in b.parts}
        missing = [n for n in names if n != "all" and n not in kinds]
        if missing:
            say(f"no part is named {listed(missing)}; there are: {', '.join(sorted(kinds))}")
    if unread:
        say(f"{plural(len(unread), 'folder')} could not be read, such as {shown(unread[0])}")
    if builds:
        next_step(a, names, chosen, say)
    return 0


def next_step(a, names, chosen, say):
    ready = [(part, content) for part, content in chosen if not content.problems]
    total = sum(content.size for _, content in ready)
    say(f"* chosen by --part {','.join(names)}: {plural(len(ready), 'folder')}, {size_text(total)} would come back")
    say("Nothing was deleted.")
    script = f"{'python' if output.WINDOWS else 'python3'} {quoted(Path(__file__).resolve())} delete"
    if a.save:
        command = f"{script} --from {quoted(a.save.resolve())}"
        with open(a.save, "x", encoding="utf-8", errors="surrogateescape") as file:  # never over one that is there
            file.write(saved_list(chosen, command))
        say(f"\nThe list is in {a.save.resolve()}. Take out what you want to keep, and then run this in a terminal yourself:")
        say(command)
    elif 0 < len(ready) <= FEW:
        say("\nTo delete them, run this in a terminal yourself:")
        say(" ".join([script, *(quoted(shown(part.path)) for part, _ in ready)]))
    elif ready:
        say("\nTo delete them, add --save FILE, take out of that file what you want to keep, and give it to delete --from.")


def quoted(path):
    return f'"{path}"' if output.WINDOWS else shlex.quote(str(path))


def saved_list(chosen, command):
    lines = [f"# Rust build output, listed on {time.strftime('%Y-%m-%d at %H:%M')}. One folder in each line.",
             "# To keep a folder, take its line out or put # in front of it. Lines with # are not read.",
             "# To delete the others, run this in a terminal; any key stops it:", f"# {command}"]
    for part, content in sorted(chosen, key=lambda c: -c[1].size):
        path, note, off = shown(part.path), f"# {size_text(content.size)}, last written {age(content.newest)}", False
        if content.programs and part.kind != "debug":
            note += f", with finished programs: {listed(content.programs)}"
        if content.problems:
            note, off = f"# left out, because it cannot go now: {content.problems[0]}", True
        elif "\n" in path or "\r" in path:
            note, off = "# left out, because its name has a line break", True
        elif time.time() - content.newest < DAY:
            note, off = f"{note}. Left out, because it may still be in use; take the # away to delete it", True
        lines += ["", note.replace("\n", " "), ("# " if off else "") + path.replace("\n", " ").replace("\r", " ")]
    return "\n".join(lines) + "\n"


def wanted_parts(a, say):
    """The parts that the command names. One that is none of Cargo's stops everything, because the list may be wrong."""
    texts = list(a.parts)
    if a.list:
        try:
            data = a.list.read_bytes()
        except OSError as error:
            raise Refusal(f"the list cannot be read: {error}") from None
        utf_16 = data.startswith((b"\xff\xfe", b"\xfe\xff"))  # what Windows PowerShell writes with >
        lines = data.decode("utf-16" if utf_16 else "utf-8-sig", "replace" if utf_16 else "surrogateescape").splitlines()
        if any("\0" in line for line in lines):
            raise Refusal(f"{a.list} is no text in UTF-8")
        texts += [line.strip() for line in lines if line.strip() and not line.lstrip().startswith("#")]
        if not texts:
            raise Refusal(f"{a.list} names no folder; every line is empty or starts with #")
    if not texts:
        raise Refusal("name the parts to delete, such as target/debug, or a saved list with --from")
    parts, wrong = {}, []
    for text in texts:
        path = output.extended(os.path.expanduser(text))
        if not os.path.lexists(path):
            say(f"already gone: {shown(path)}")
            continue
        if output.is_real_folder(path) and output.is_empty(path):
            say(f"already empty: {shown(path)}")
            continue
        part = output.find_part(path)
        if part:
            parts[os.path.normcase(path)] = part
        elif os.path.isdir(path) and output.is_build_folder(path):
            names = listed([p.name for p in output.look_into(path)[0]]) or "none"
            wrong.append(f"{shown(path)}\n  is a whole build folder; name its parts: {names}")
        else:
            wrong.append(f"{shown(path)}\n  is no part of a Rust build folder")
    if wrong:
        raise Refusal("these cannot be deleted:\n" + "\n".join(wrong))
    return [p for p in parts.values() if p.kind != "incremental" or os.path.normcase(p.guards[0]) not in parts]


def review(parts, contents, screen):
    """Show what will go and what stays. Returns the parts that can go, and for each other one the reason."""
    ready, left = [], {}
    for part, content in zip(parts, contents):
        screen.line()
        screen.line(shown(part.path), "cyan")
        screen.line(f"  {size_text(content.size)} in {plural(len(content.files), 'file')}, last written {age(content.newest)}")
        if content.programs:
            screen.line(f"  finished programs that go too: {listed(content.programs)}")
        if content.kept:
            screen.line(f"  stays, not made by Cargo: {sized(content.kept, part.path)}")
        if content.problems:
            left[part.path] = content.problems[0]
            screen.line(f"  SKIPPED: {content.problems[0]}", "yellow")
            continue
        if time.time() - content.newest < DAY:
            screen.line("  WARNING: written to in the last 24 hours. Someone may still be working with it.", "yellow")
        ready.append((part, content))
    return ready, left


def open_folder(path):
    """Open a folder in a way that a link put in its place, or in that of a folder above it, cannot lead the deletion elsewhere."""
    if not output.WINDOWS:  # from the top down without following a link; names are then deleted in the open folder itself
        way, last = getattr(os, "O_PATH", os.O_RDONLY) | os.O_DIRECTORY | os.O_NOFOLLOW, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
        names = [n for n in path.split(os.sep) if n]
        here = os.open(os.sep, way if names else last)
        for i, name in enumerate(names, 1):
            above = here
            try:
                here = os.open(name, way if i < len(names) else last, dir_fd=above)
            except OSError as error:
                if error.errno in (errno.ELOOP, errno.ENOTDIR):
                    raise OSError(error.errno, SWAPPED) from None
                raise
            finally:
                os.close(above)
        return here
    # Others may read and write in it, but as long as it is open, nobody can rename or replace it or a folder above it.
    opened = msvcrt.open_osfhandle(windows_open()(path, 0x1, 0x3, None, 3, 0x02200000, None), os.O_RDONLY)
    if output.extended(path) != path:
        os.close(opened)
        raise OSError(errno.ENOTDIR, SWAPPED)
    return opened


@functools.cache
def windows_open():
    """CreateFileW, which can open a folder. An error comes as an OSError."""
    import ctypes
    from ctypes import wintypes

    def check(handle, *_):
        if handle == wintypes.HANDLE(-1).value:
            raise ctypes.WinError(ctypes.get_last_error())
        return handle
    call = ctypes.WinDLL("kernel32", use_last_error=True).CreateFileW
    call.argtypes = (wintypes.LPCWSTR, *[wintypes.DWORD] * 2, ctypes.c_void_p, *[wintypes.DWORD] * 2, wintypes.HANDLE)
    call.restype, call.errcheck = wintypes.HANDLE, check
    return call


class Folder:
    """An open folder, in which one name after the other is deleted."""

    def __init__(self, path):
        self.path, self.mode = path, None
        self.handle = open_folder(path)

    def close(self):
        if self.mode is not None:
            with contextlib.suppress(OSError):
                os.fchmod(self.handle, self.mode)
        os.close(self.handle)

    def loosen(self):
        """Linux and macOS ask for the right to write in the folder, not in the file. Returns whether that was missing and is
        there now. It goes again when the folder is closed."""
        mode = stat.S_IMODE(os.fstat(self.handle).st_mode)
        if mode & 0o300 == 0o300:
            return False
        os.fchmod(self.handle, mode | 0o700)
        self.mode = mode
        return True

    def remove(self, name, folder, elsewhere):
        """Delete one name. Returns the reason when it stays.

        Windows deletes no read-only file. The mark belongs to the file and not to the name, so when the file has another name
        outside the part, taking the mark away would change that other file; then this name stays."""
        path, act, read_only = os.path.join(self.path, name), os.rmdir if folder else os.unlink, False
        for attempt in range(TRIES):
            try:
                if output.WINDOWS:
                    act(path)
                else:
                    act(name, dir_fd=self.handle)
                return None
            except FileNotFoundError:
                return None
            except OSError as error:
                reason = error.strerror
                if not isinstance(error, PermissionError) and not (folder and output.WINDOWS):
                    break
            try:
                if not output.WINDOWS:
                    if not self.loosen():
                        break
                elif os.lstat(path).st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
                    if elsewhere:
                        reason = "it is read-only, and the same file has another name outside this folder"
                        break
                    os.chmod(path, stat.S_IWRITE)
                    read_only = True
                else:
                    time.sleep(0.1)  # a file that was just deleted can keep its place until a scanner lets go of it
            except OSError as error:
                reason = error.strerror
                break
        if read_only:
            with contextlib.suppress(OSError):
                os.chmod(path, stat.S_IREAD)
        return reason


class Deletion:
    """Deletes part after part, names each item first, and looks for a key before each one."""

    def __init__(self, ready, screen, stop):
        self.ready, self.screen, self.stop = ready, screen, stop
        self.files = self.folders = self.size = 0
        self.failed = []  # path, reason
        self.staying = set()  # the paths of these and of what Cargo did not make, and the folders they lie in
        self.unfinished = []  # parts that were not finished when someone stopped
        self.folder = None  # the open one
        self.read = 0
        self.progress = Progress(sum(self.items(c) for _, c in ready), sum(c.size for _, c in ready), len(ready))

    @staticmethod
    def items(content):
        """How many names there are to delete."""
        return len(content.files) + len(content.folders)

    def run(self, left):
        for number, (part, content) in enumerate(self.ready, 1):
            self.progress.part = number
            done = self.progress.files_done
            try:
                self.progress.files_done = done + self.empty(part, content)  # also when something in the part stayed
            except Stopped:
                self.unfinished = [p.path for p, _ in self.ready[number - 1:]]
                return
            except (output.InUse, OSError) as error:
                left[part.path] = str(error)
                self.progress.files -= self.items(content)
                self.progress.size -= content.size
            finally:
                self.leave()

    def empty(self, part, seen):
        """Delete what Cargo made in one part. Reads it again first, because the review can be some minutes old.

        A profile folder and its lock files stay. A build that waits now has a lock file open: were it deleted, that build
        would go on with a lock that the next build does not see, and both would write here at the same time."""
        with output.Hold(part):
            content = output.Reader(self.look_up, output.running_programs()).read(part)
            if content.problems:
                raise output.InUse(content.problems[0])
            self.progress.files += self.items(content) - self.items(seen)
            self.progress.size += content.size - seen.size
            for path, _ in content.kept:
                self.stay(path)
            for path, size, elsewhere in content.files:
                self.item(path, size, elsewhere=elsewhere)
            for path in reversed(content.folders):
                if path not in self.staying:
                    self.item(path, folder=True)
        return self.items(content)

    def look_up(self):
        """Look for a key while a part is read again, at every 64th name, because asking takes as long as reading one."""
        self.read += 1
        if self.read % 64 == 1 and self.stop():
            raise Stopped

    def item(self, path, size=0, elsewhere=False, folder=False):
        """Name one item and delete it, unless someone wants to stop."""
        if self.stop():
            raise Stopped
        self.screen.line(shown(path) + (os.sep if folder else ""))
        reason = self.remove(path, folder, elsewhere)
        self.progress.files_done += 1
        self.progress.size_done += size
        if reason:
            self.failed.append((path, reason))
            self.stay(path)
            self.screen.line(f"  NOT DELETED: {reason}", "red")
        elif folder:
            self.folders += 1
        else:
            self.files += 1
            self.size += size

    def remove(self, path, folder, elsewhere):
        """Delete one name in its folder, which stays open for the next one. Returns the reason when it stays."""
        above, name = os.path.split(path)
        try:
            if not self.folder or self.folder.path != above:
                self.leave()
                self.folder = Folder(above)
            return self.folder.remove(name, folder, elsewhere)
        except FileNotFoundError:
            return None
        except OSError as error:
            return error.strerror

    def leave(self):
        if self.folder:
            self.folder.close()
        self.folder = None

    def stay(self, path):
        """Note that something stays, and so do the folders above it."""
        while path not in self.staying and path != os.path.dirname(path):
            self.staying.add(path)
            path = os.path.dirname(path)


def drives(paths):
    """The free space on each disk that the folders lie on, by the name of the disk."""
    free = {}
    for path in paths:
        while not os.path.isdir(path) and os.path.dirname(path) != path:
            path = os.path.dirname(path)
        root = path
        while not os.path.ismount(root) and os.path.dirname(root) != root:
            root = os.path.dirname(root)
        try:
            free[shown(root)] = shutil.disk_usage(path).free
        except OSError:
            pass  # a disk that does not say, or that is gone
    return free


def delete_parts(a):
    screen = Screen(plain=a.plain)
    if not Stop.possible():
        raise Refusal("no key press can reach the script here, so nobody could stop it. Run it in a terminal window yourself; "
                      "Git Bash in its own window does not pass on single keys, so use PowerShell, cmd or Windows Terminal there")
    parts = wanted_parts(a, screen.line)
    if not parts:
        screen.line("Nothing is left to delete.")
        return 0
    with Stop() as stop:
        try:
            ready, left = review(parts, read_all(parts, screen, stop), screen)
        except Stopped:
            screen.line(f"STOPPED: {stop.why}. Nothing was deleted.", "yellow")
            return 3
        if not ready:
            screen.line("\nNothing was deleted.")
            return 1
        before, began = drives(p.build for p, _ in ready), time.monotonic()
        screen.line()
        screen.line(f"DELETING {size_text(sum(c.size for _, c in ready))} in {plural(len(ready), 'folder')} for good, without the "
                    "recycle bin. Press any key to stop.", "yellow")
        work = Deletion(ready, screen, stop)
        screen.start(work.progress)
        try:
            work.run(left)
        finally:
            screen.finish()
        return report(work, left, before, time.monotonic() - began, stop, screen)  # still without an end by Ctrl+C in the middle


def report(work, left, before, seconds, stop, screen):
    stopped = bool(work.unfinished)
    screen.line()
    if stopped:
        screen.line(f"STOPPED: {stop.why}. Only what is named above was deleted.", "yellow")
        screen.line("Cargo builds again what is missing in a folder that is half empty.")
    elif left or work.failed:
        screen.line("DONE, but not everything could go.", "yellow")
    else:
        screen.line("DONE.", "green")
    screen.line(f"Deleted {plural(work.files, 'file')} and {plural(work.folders, 'folder')} in {plural(round(seconds), 'second')}; "
                f"{size_text(work.size)} came back.")
    for name, free in drives(p.build for p, _ in work.ready).items():
        screen.line(f"Free on {name}: {size_text(before.get(name, free))} before, {size_text(free)} now.")
    for title, items in (("Not finished:", [(path, "") for path in work.unfinished]), ("Skipped:", list(left.items())),
                         ("Not deleted:", work.failed)):
        if items:
            screen.line(title)
        for path, reason in items[:20]:
            screen.line(f"  {shown(path)}{': ' * bool(reason)}{reason}")
        if len(items) > 20:
            screen.line(f"  and {len(items) - 20} more")
    if any(p.is_profile for p, _ in work.ready):
        screen.line("The profile folders stay with Cargo's empty lock files, because a build may be waiting for them.")
    return 3 if stopped else 1 if left or work.failed else 0


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in ("list", "delete", "-h", "--help"):
        argv.insert(0, "list")
    a = parser().parse_args(argv)
    try:
        return delete_parts(a) if a.command == "delete" else list_builds(a)
    except (Refusal, OSError, RuntimeError) as error:
        print(f"clean_builds cannot do this: {error}", file=sys.stderr)
        return 2
    except ScreenGone:
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())  # so that Python does not complain at its end
        return 3
    except KeyboardInterrupt:  # Stop takes it from the first item to the end of the report
        print("\nstopped" if a.command == "delete" else "\nstopped; nothing was deleted", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
