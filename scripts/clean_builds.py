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
can press a key it refuses. What Cargo did not make stays, and so does a part that Cargo or a running program uses.

Exit status 0 means done, 1 that something you named is still there, 2 that nothing was done, 3 that you stopped it.
"""
from __future__ import annotations

import argparse
import os
import shlex
import shutil
import stat
import sys
import time
from concurrent.futures import ThreadPoolExecutor, wait
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the skill's folder
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_output as output  # noqa: E402
import cargo_runs as cargo  # noqa: E402
from build_output import shown  # noqa: E402
from live_terminal import Progress, Screen, ScreenGone, Stop, size_text  # noqa: E402

DAY = 86400
PROFILES = {"dev": "debug", "test": "debug", "bench": "release"}  # profiles that Cargo keeps under another name
READERS = min(4, os.cpu_count() or 1)
FEW = 3  # so many folders fit in a command; more go into a list
TRIES = 10  # for a file that a virus scanner or an indexer has open for a moment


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
    running, seen, halted = output.running_programs(), [0], []

    def visit(_):
        seen[0] += 1
        if halted:
            raise Stopped

    def read(part):
        return output.Reader(visit, running).read(part)

    with ThreadPoolExecutor(READERS) as pool:
        tasks = [pool.submit(read, part) for part in parts]
        try:
            left = set(tasks)
            while left:
                left = wait(left, timeout=0.1).not_done
                done = len(tasks) - len(left)
                screen.status(f"reading: {done} of {plural(len(tasks), 'part')}, {plural(seen[0], 'folder')}")
                if stop and stop():
                    raise Stopped
        except BaseException:
            halted.append(True)
            for task in tasks:
                task.cancel()
            raise
        finally:
            screen.clear()
    contents = [task.result() for task in tasks]
    for part, content in zip(parts, contents):  # one after the other: parts of one build folder share their locks
        reason = output.out_of_sight(part.path) or output.in_use(part)
        content.problems[:0] = [reason] if reason else []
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
        self.parts, self.others = output.look_into(path)
        self.whole = [p for p in self.parts if p.kind != "incremental"]
        self.contents = {}

    def rows(self, names):
        """The parts, the largest first, each incremental folder below its profile: part, size, files, content, chosen."""
        for part in sorted(self.whole, key=lambda p: -self.contents[p.path].size):
            content, chosen = self.contents[part.path], is_chosen(part, names)
            yield part, content.size, len(content.files), content, chosen
            for inner in self.parts:
                if inner.kind == "incremental" and inner.guards == [part.path] and content.incremental_files:
                    yield inner, content.incremental, content.incremental_files, content, not chosen and is_chosen(inner, names)


def show_builds(builds, names, say):
    """Print every build folder. Returns the chosen parts: part, size, content."""
    chosen, places = [], {b.path for b in builds}
    for build in builds:
        say()
        say(shown(build.path))
        for part, size, files, content, wanted in build.rows(names):
            inner = part.kind == "incremental"
            mark = " " if not wanted else "!" if content.problems else "*"
            name = "  incremental" if inner else part.name
            row = f"  {mark} {name:36} {size_text(size):>10} {files:>9,} files"
            if not inner:
                row += f"  {age(content.newest)}"
                if content.programs and part.kind != "debug":
                    row += f"  programs: {listed(content.programs)}"
                if part.kind == "tmp":
                    row += "  filled by the project's tests"
            say(row)
            if wanted:
                chosen.append((part, size, content))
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
    ready = [(part, size, content) for part, size, content in chosen if not content.problems]
    total = sum(size for _, size, _ in ready)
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
        say(" ".join([script, *(quoted(shown(part.path)) for part, _, _ in ready)]))
    elif ready:
        say("\nTo delete them, add --save FILE, take out of that file what you want to keep, and give it to delete --from.")


def quoted(path):
    return f'"{path}"' if output.WINDOWS else shlex.quote(str(path))


def saved_list(chosen, command):
    lines = [f"# Rust build output, listed on {time.strftime('%Y-%m-%d at %H:%M')}. One folder in each line.",
             "# To keep a folder, take its line out or put # in front of it. Lines with # are not read.",
             "# To delete the others, run this in a terminal; any key stops it:", f"# {command}"]
    for part, size, content in sorted(chosen, key=lambda c: -c[1]):
        path, note, off = shown(part.path), f"# {size_text(size)}, last written {age(content.newest)}", False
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


def remove_file(path, elsewhere):
    """Delete one name. Returns the reason when it stays.

    Windows deletes no read-only file. The mark belongs to the file and not to the name, so when the file has another name
    outside the part, taking the mark away would change that other file; then this name stays."""
    for attempt in range(TRIES):
        try:
            os.unlink(path)
            return None
        except FileNotFoundError:
            return None
        except PermissionError as error:
            reason = error.strerror
        except OSError as error:
            return error.strerror
        try:
            if not output.WINDOWS:
                if not loosen(os.path.dirname(path)):
                    return reason
            elif os.lstat(path).st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
                if elsewhere:
                    return "it is read-only, and the same file has another name outside this folder"
                os.chmod(path, stat.S_IWRITE)
            else:
                time.sleep(0.1)
        except OSError as error:
            return error.strerror
    return reason


def loosen(path):
    """Linux and macOS ask for the right to write in the folder, not in the file. Returns whether that was missing."""
    mode = os.stat(path).st_mode
    if mode & 0o300 == 0o300:
        return False
    os.chmod(path, mode | 0o700)
    return True


def remove_folder(path):
    for attempt in range(TRIES):
        try:
            os.rmdir(path)
            return None
        except FileNotFoundError:
            return None
        except OSError as error:
            reason = error.strerror
        try:
            if not output.WINDOWS:
                if not loosen(os.path.dirname(path)):
                    return reason
            elif os.lstat(path).st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
                os.chmod(path, stat.S_IWRITE)
            else:
                time.sleep(0.1)  # a file that was just deleted can keep its place until a scanner lets go of it
        except OSError as error:
            return error.strerror
    return reason


class Deletion:
    """Deletes part after part, names each item first, and looks for a key before each one."""

    def __init__(self, ready, screen, stop):
        self.ready, self.screen, self.stop = ready, screen, stop
        self.files = self.folders = self.size = 0
        self.failed = []  # path, reason
        self.staying = []  # the paths of these, and of what Cargo did not make
        self.unfinished = []  # parts that were not finished when someone stopped
        self.progress = Progress(sum(self.items(p, c) for p, c in ready), sum(c.size for _, c in ready), len(ready))

    @staticmethod
    def items(part, content):
        """How many names there are to delete, with the lock files and the folder of a profile."""
        locks = 1 + len(content.locks) if part.is_profile else 0
        return len(content.files) + len(content.folders) + locks

    def run(self, left):
        for number, (part, content) in enumerate(self.ready, 1):
            self.progress.part = number
            done = self.progress.files_done
            try:
                items = self.empty(part, content)
                self.progress.files_done = done + items  # also when something in the part stayed
                if not self.stays_in(part.path):
                    self.tidy(part)
            except Stopped:
                self.unfinished = [p.path for p, _ in self.ready[number - 1:] if os.path.lexists(p.path)]
                return
            except (output.InUse, OSError) as error:
                left[part.path] = str(error)
                self.progress.files -= self.items(part, content)
                self.progress.size -= content.size

    def empty(self, part, seen):
        """Delete what Cargo made in one part. Reads it again first, because the review can be some minutes old."""
        with output.Hold(part):
            content = output.Reader(running=output.running_programs()).read(part)
            if content.problems:
                raise output.InUse(content.problems[0])
            self.progress.files += self.items(part, content) - self.items(part, seen)
            self.progress.size += content.size - seen.size
            self.staying += [path for path, _ in content.kept]
            for path, size, elsewhere in content.files:
                self.item(path, lambda p=path, e=elsewhere: remove_file(p, e), size)
            for path in reversed(content.folders):
                if not self.stays_in(path):
                    self.item(path, lambda p=path: remove_folder(p), folder=True)
        if part.is_profile and not self.stays_in(part.path):
            for name in output.LOCKS:  # after the locks are free, because Windows keeps an open file
                path = os.path.join(part.path, name)
                if os.path.exists(path):
                    self.item(path, lambda p=path: remove_file(p, False))
            self.item(part.path, lambda: remove_folder(part.path), folder=True)
        return self.items(part, content)

    def item(self, path, remove, size=0, folder=False):
        """Name one item and delete it, unless someone wants to stop."""
        if self.stop():
            raise Stopped
        self.screen.line(shown(path) + (os.sep if folder else ""))
        reason = remove()
        self.progress.files_done += 1
        self.progress.size_done += size
        if reason:
            self.failed.append((path, reason))
            self.staying.append(path)
            self.screen.line(f"  NOT DELETED: {reason}", "red")
        elif folder:
            self.folders += 1
        else:
            self.files += 1
            self.size += size

    def stays_in(self, folder):
        """Whether something in the folder stays, or the folder itself."""
        return any(path == folder or path.startswith(folder + os.sep) for path in self.staying)

    def tidy(self, part):
        """A build folder, or the folder of a target triple in it, that holds only Cargo's own notes now goes too."""
        here = os.path.dirname(part.path if part.kind != "incremental" else part.guards[0])
        while len(here) >= len(part.build):
            try:
                rest = output.entries(here)
            except OSError:
                return
            if os.path.ismount(here) or any(e.name not in output.NOTES or not e.is_file(follow_symlinks=False) for e in rest):
                return
            self.progress.files += len(rest) + 1
            for e in rest:
                self.item(e.path, lambda p=e.path: remove_file(p, False))
            self.item(here, lambda p=here: remove_folder(p), folder=True)
            here = os.path.dirname(here)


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
    return report(work, left, before, time.monotonic() - began, stop, screen)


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
    except (Refusal, OSError) as error:
        print(f"clean_builds cannot do this: {error}", file=sys.stderr)
        return 2
    except ScreenGone:
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())  # so that Python does not complain at its end
        return 3
    except KeyboardInterrupt:
        print("\nstopped; nothing was deleted", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
