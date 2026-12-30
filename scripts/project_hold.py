"""Keep a project to one revert check at a time, and keep the copies that put its files back.

Used by the other scripts; it has no command line of its own. Both live in the folder .revert-check in the project: cargo clean
does not touch it, --restore finds it without cargo, and Git ignores it. It is there only during a check, after a check that
was cut off, or while it holds the copy of a file that someone changed during a check.

  lock       locked by the running check; the system frees it when that check ends, in whatever way
  run.json   the system the check runs on, the folder it was started for, and the files that are without the fix now. A check
             has it from its first moment to its last, and only one can create it. That also keeps Windows and WSL apart,
             which do not see each other's locks
  0.fixed    the first file's bytes before the check; 0.undone, its bytes without the fix
  kept-...   texts from before a check, for files that someone changed during it

log_folder() and is_running() keep the logs of a running check, of either script, from being deleted.
"""
from __future__ import annotations

import contextlib
import errno
import json
import os
import platform
import re
import time
import uuid
from pathlib import Path

import apply_edits as edits

FOLDER = ".revert-check"
RECORD = "run.json"
MADE_HERE = re.compile(r"(?:lock|run\.json|\.gitignore|\d+\.(?:fixed|undone))(?:\.\w+\.tmp)?")
SHOWN = 1.0  # seconds that the record names the changed files at least; rust_check.py looks for them every 0.2 s
STARTING = 5.0  # seconds in which a new log folder counts as that of a running check, which may not have locked it yet


class Busy(ValueError):
    """The project cannot be held, or its record cannot be used; the message says why."""


def this_system():
    """The system whose locks a check can see. Windows and WSL do not see each other's."""
    distribution = os.environ.get("WSL_DISTRO_NAME")
    return f"{f'WSL {distribution}' if distribution else platform.system()} on {platform.node()}"


def lock(handle):
    """Lock an open file, or raise BlockingIOError when another process has it."""
    try:
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as error:
        if error.errno in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
            raise BlockingIOError from None
        raise


@contextlib.contextmanager
def log_folder(base):
    """A new folder in `base` for the logs of one check. The file lock in it is locked until the check ends, in whatever way,
    so that nothing deletes logs that are still being written."""
    folder = base / f"{time.strftime('%Y%m%d-%H%M%S')}-{os.getpid()}"
    folder.mkdir(parents=True)
    with open(folder / "lock", "ab") as handle:
        for _ in range(100):
            try:
                lock(handle)
            except BlockingIOError:  # is_running() has it for a moment
                time.sleep(0.01)
                continue
            except OSError:
                pass  # a disk without locks
            break
        yield folder


def is_running(folder):
    """Whether the check that made a log folder is still running, or has just begun."""
    file = os.path.join(folder, "lock")
    try:
        with open(file, "rb") as handle:
            lock(handle)
    except BlockingIOError:
        return True
    except (FileNotFoundError, NotADirectoryError):
        file = folder
    return os.path.isdir(folder) and abs(time.time() - os.stat(file).st_mtime) < STARTING


def find(project):
    """The nearest folder with a record: the project's own, or one above it. Needs no cargo, so it can meet the record of a
    check that has nothing to do with this project."""
    return next((f for f in (project, *project.parents) if os.path.isfile(f / FOLDER / RECORD)), None)


def folders(about):
    """The folders that a check of a workspace holds, in the same order for every check: the workspace's, and that of each
    member outside of it, because cargo tests them all. `about` is what cargo metadata says."""
    root = Path(about["workspace_root"]).resolve()
    members = [Path(p["manifest_path"]).resolve().parent for p in about["packages"] if p["id"] in about["workspace_members"]]
    return list(dict.fromkeys([root, *(m for m in members if not m.is_relative_to(root))]))


def held_by(about, project):
    """The one of these folders that keeps the copies for a check of this project."""
    root, *others = folders(about)
    return root if project.is_relative_to(root) else next((f for f in others if project.is_relative_to(f)), root)


def without_fix(root):
    """Whether files of the folder are without their fix now: a check has changed them, or was cut off before they were back."""
    return files_out(root / FOLDER)


def files_out(folder):
    """The same, for the folder that holds the record."""
    try:
        return bool(json.loads(edits.patiently((folder / RECORD).read_bytes))["files"])
    except (FileNotFoundError, NotADirectoryError):
        return False
    except (PermissionError, ValueError, KeyError, TypeError):
        return True  # there is a record, and it does not say that the files are back


class Hold:
    """The sole right to change a project's files, from taking it to release()."""

    def __init__(self, root, project=None):
        self.root, self.folder, self.project = root, root / FOLDER, project or root
        self.since = None  # when this check wrote down which files it changes
        self.handle = self.take()
        try:
            self.record = self.read()
            if self.record and self.record["files"]:  # an earlier check was cut off; all of its record stays
                self.project = root / self.record["project"]
            else:
                self.write({})
        except BaseException:
            self.handle.close()
            raise

    def take(self):
        for attempt in range(20):
            try:
                self.folder.mkdir(exist_ok=True)
                if self.folder.resolve() != self.folder or any((self.folder / name).is_symlink() for name in ("lock", RECORD)):
                    raise Busy(f"{self.folder}, or the file lock or {RECORD} in it, is a link; they must be the project's own")
                handle = open(self.folder / "lock", "ab")
            except (FileNotFoundError, FileExistsError, PermissionError):  # the check before this one is just removing it
                if attempt == 19:
                    raise
                time.sleep(0.05)
                continue
            try:
                lock(handle)
                if self.is_here(handle):
                    return handle
            except BlockingIOError:
                handle.close()
                raise Busy(f"another revert check of {self.root} is running") from None
            except BaseException:
                handle.close()
                raise
            handle.close()  # it was the lock of a check that has ended
        raise Busy(f"{self.folder} keeps changing; try again")

    def is_here(self, handle):
        """Whether an open lock is still the one in the folder."""
        try:
            return os.path.samestat(os.fstat(handle.fileno()), os.stat(self.folder / "lock"))
        except FileNotFoundError:
            return False

    def read(self):
        """The record of an earlier check that was cut off, or None."""
        path = self.folder / RECORD
        try:
            text = edits.patiently(path.read_bytes)
        except FileNotFoundError:
            return None
        try:
            record = json.loads(text)
            texts = [record["system"], record["project"], *record["files"].keys(), *record["files"].values()]
            if not all(isinstance(t, str) for t in texts) or not all(k.isdigit() for k in record["files"]):
                raise ValueError("wrong types")
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise Busy(f"{path} cannot be read ({error}); the copies of the files are beside it") from None
        if record["system"] != this_system():
            raise Busy(f"a check that was started on {record['system']} is running or was cut off; when it no longer runs, "
                       f"use --restore there (with --wsl for a WSL system). The copies of the files are in {self.folder}")
        return record

    def write(self, files):
        """Save the record in one step, so that it is never half there."""
        record = {"system": this_system(), "project": Path(os.path.relpath(self.project, self.root)).as_posix(), "files": files}
        path, data = self.folder / RECORD, json.dumps(record).encode()
        if self.record:
            new = edits.beside(path, data)
            try:
                edits.patiently(os.replace, new, path)
            finally:
                edits.remove(new)
        else:
            try:
                edits.create(path, data)
            except FileExistsError:
                raise Busy(f"a check on another system has just started in {self.root}; try again when it has ended") from None
            if not self.is_here(self.handle):  # the check before this one, on another system, has just removed the folder
                edits.remove(path)
                raise Busy(f"{self.folder} keeps changing; try again")
        self.record = record

    def save(self, changes):
        """Keep a copy of every file, and then write down which files change."""
        self.put(".gitignore", b"*\n")
        for i, c in enumerate(changes):
            self.put(f"{i}.fixed", c.before, c.path)
            self.put(f"{i}.undone", c.after)
        self.write({str(i): c.path.relative_to(self.root).as_posix() for i, c in enumerate(changes)})
        self.since = time.monotonic()

    def put(self, name, data, like=None):
        """Write a file of this folder. What has its name goes first, so a link there is never followed."""
        edits.remove(self.folder / name)
        edits.create(self.folder / name, data, like)

    def put_back(self, afterwards=lambda files: None):
        """Give every file in the record its text from before the check. A file that someone changed in the meantime keeps the
        change, and the text from before the check is kept too. Returns the files that are as they were, and what is not right.
        `afterwards` gets these files while the record still names them, because it may write them once more."""
        good, problems, waiting = [], [], {}
        kept = self.folder / f"kept-{time.strftime('%Y%m%d-%H%M%S')}-{os.getpid()}"
        for name in self.record["files"].values():
            path = self.root / name
            if path.resolve() != path or not path.is_relative_to(self.root) or path == self.root:
                raise Busy(f"the record names {name}, which is not a file inside {self.root}; nothing was put back")
        for i, name in self.record["files"].items():
            path = self.root / name
            try:
                fixed, undone = (self.copy(f"{i}.{kind}") for kind in ("fixed", "undone"))
                now = path.read_bytes() if path.exists() else None
                if now is None:
                    try:
                        edits.create(path, fixed, self.folder / f"{i}.fixed")
                        now = fixed
                    except FileExistsError:  # someone has just saved it again
                        now = path.read_bytes()
                if now == undone != fixed:
                    edits.write([edits.Change(path, undone, fixed.decode("utf-8", "surrogateescape"))])
                elif now != fixed:
                    copy = kept / name
                    copy.parent.mkdir(parents=True, exist_ok=True)
                    edits.create(copy, fixed, self.folder / f"{i}.fixed")
                    problems.append(f"{path} was changed during the check and stays as it is; its text from before is in {copy}")
                    continue
                good.append(path)
            except OSError as error:
                waiting[i] = name
                problems.append(f"{path} could not be put back ({error}); try again with --restore, or copy {self.folder / f'{i}.fixed'}")
        self.shorten({i: name for i, name in self.record["files"].items() if i in waiting or self.root / name in good})
        afterwards(good)
        self.shorten(waiting)
        return good, problems

    def shorten(self, files):
        """Take the files out of the record that need nothing any more."""
        if files != self.record["files"]:
            if self.since is not None:
                time.sleep(max(0.0, self.since + SHOWN - time.monotonic()))  # or a round of checks that runs now could miss it
            self.write(files)

    def copy(self, name):
        path = self.folder / name
        if path.is_symlink():
            raise OSError(f"{path} is a link")
        return path.read_bytes()

    def release(self):
        """Remove what is no longer needed and let the next check in. Files that still wait to be put back keep everything."""
        try:
            if not self.record["files"]:
                self.clear()
        finally:
            self.handle.close()

    def clear(self):
        """The record keeps every other check out until this one is done. So it goes last, or together with the lock."""
        names = [p.name for p in self.folder.iterdir()]
        if all(MADE_HERE.fullmatch(n) for n in names):
            aside = self.root / f"{FOLDER}-{uuid.uuid4().hex[:12]}"
            try:
                self.move(aside)
            except OSError:  # Windows, and WSL on a Windows drive, move no folder while a file in it is open
                self.handle.close()
                try:
                    edits.patiently(self.move, aside)
                except OSError:
                    return  # the next check has it open already, and removes it when it ends
            for name in sorted(names, reverse=True):  # .gitignore last
                edits.remove(aside / name)
            try:
                aside.rmdir()
            except OSError:
                pass
            return
        for name in names:  # a text that is kept needs the folder, and then the lock stays too
            if MADE_HERE.fullmatch(name) and name not in ("lock", RECORD, ".gitignore"):
                edits.remove(self.folder / name)
        edits.remove(self.folder / RECORD)

    def move(self, aside):
        """Take the folder with the lock and the record away in one step."""
        if files_out(self.folder):
            raise OSError("the next check has the project already")
        os.rename(self.folder, aside)
        if files_out(aside):  # it came after that look, and was cut off, or its open lock would have kept the folder here
            os.rename(aside, self.folder)
            raise OSError("the next check had the project already")
