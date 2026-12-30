"""Find Cargo's build folders, and tell what the parts of one are, what they hold and whether something uses them.

Used by clean_builds.py; it has no command line of its own. Everything here only reads, except that Hold takes the locks
Cargo itself uses, so that no build starts in a folder while it is being emptied.

  build folder   what Cargo calls the target or build directory, whatever its name is
  part           a folder in it that can go by itself: a profile folder such as debug, its incremental folder, doc, tmp, ...
"""
from __future__ import annotations

import errno
import os
import re
import stat
import time
from collections import Counter
from dataclasses import dataclass, field

import project_hold as holds

WINDOWS = os.name == "nt"
LOCKS = (".cargo-lock", ".cargo-build-lock", ".cargo-artifact-lock")  # which of them a profile folder has depends on Cargo
TAG = b"Signature: 8a477f597d28d172789f06886806bc55"  # the first line of any CACHEDIR.TAG
RUSTC_INFO = ".rustc_info.json"
NOTES = {RUSTC_INFO, "CACHEDIR.TAG", ".rustdoc_fingerprint.json", ".future-incompat-report.json"}  # small files at the top
OUTPUT = {".fingerprint", "build", "deps", "examples", "incremental"}  # what Cargo makes in a profile folder
# Parts that are no profile, and what a name in such a folder looks like that its maker put there. People can have a doc
# folder of their own beside their build output, so the name of the folder alone says nothing.
NAMED = {"doc": r"\.lock|settings\.html|search-index\.js", "package": r".+\.crate", "cargo-timings": r"cargo-timing.*\.html",
         "rust-check": r"\d{8}-\d{6}(-\d+)?", "revert-check": r"\d{8}-\d{6}(-\d+)?"}
CHECKS = ("rust-check", "revert-check")  # the logs of this skill's own scripts, one folder for each run
FLYCHECK = re.compile(r"flycheck\d+")  # rust-analyzer's output of the checks it runs
SUFFIXES = (".dll.lib", ".dll.exp", ".dll.a", ".exe", ".pdb", ".dll", ".lib", ".exp", ".rlib", ".rmeta", ".so", ".dylib", ".dSYM",
            ".dwp", ".wasm", ".js", ".efi", ".d", ".a")
# The names that Cargo and the compiler give. Whatever has another name in one of their folders, someone else put there.
HASH = re.compile(r"[0-9a-f]{16}")
MADE = re.compile(r".*-[0-9a-f]{16}(?![0-9A-Za-z]).*|.+\.rcgu\..+|(?:rustc|rmeta)[0-9A-Za-z]{6}", re.S)
SESSION = re.compile(r"s-.+", re.S)  # what lies in incremental/<crate>
NEVER_SEARCHED = {".git", "node_modules"}
LINK_TAGS = {getattr(stat, "IO_REPARSE_TAG_SYMLINK", None), getattr(stat, "IO_REPARSE_TAG_MOUNT_POINT", None)} - {None}


@dataclass
class Part:
    build: str  # the build folder
    path: str
    name: str  # its path in the build folder, with /
    kind: str  # what the user chooses it by: debug, release, another profile, incremental, doc, flycheck, ...
    guards: list[str]  # the profile folders whose locks Cargo holds while it writes here

    @property
    def is_profile(self):
        return self.path in self.guards


@dataclass
class Content:
    files: list[tuple[str, int, bool]] = field(default_factory=list)  # path, bytes that come back, named elsewhere too
    folders: list[str] = field(default_factory=list)  # each after the folder that holds it
    size: int = 0  # bytes that come back
    newest: float = 0.0  # the last write
    locks: list[str] = field(default_factory=list)  # the names of Cargo's lock files
    programs: list[str] = field(default_factory=list)  # finished programs
    kept: list[tuple[str, int]] = field(default_factory=list)  # what Cargo did not make, with its size
    problems: list[str] = field(default_factory=list)  # why nothing here can be deleted
    inner: Content | None = None  # the same about the incremental folder of a profile, as far as it can go by itself


class InUse(Exception):
    """Cargo, or something else that takes its locks, is working in the folder."""


def extended(path):
    """The absolute path without links, in the form that lets Windows open names longer than 260 characters."""
    path = os.path.realpath(path)
    if not WINDOWS or path.startswith("\\\\?\\"):
        return path
    return "\\\\?\\UNC\\" + path[2:] if path.startswith("\\\\") else "\\\\?\\" + path


def shown(path):
    """A path as people write it."""
    if path.startswith("\\\\?\\UNC\\"):
        return "\\\\" + path[8:]
    return path[4:] if path.startswith("\\\\?\\") else path


def is_link(entry):
    if entry.is_symlink():
        return True
    return WINDOWS and getattr(entry.stat(follow_symlinks=False), "st_reparse_tag", 0) in LINK_TAGS  # a junction


def is_folder(entry):
    return entry.is_dir(follow_symlinks=False) and not is_link(entry)


def is_real_folder(path):
    """Whether a path names a folder and no link to one."""
    try:
        info = os.lstat(path)
    except OSError:
        return False
    return stat.S_ISDIR(info.st_mode) and getattr(info, "st_reparse_tag", 0) not in LINK_TAGS


def entries(folder):
    with os.scandir(folder) as found:
        return sorted(found, key=lambda e: e.name)


def names_in(folder):
    """The names in a folder; none when it cannot be read, so nothing in it counts as Cargo's."""
    try:
        return os.listdir(folder)
    except OSError:
        return []


def is_empty(folder):
    """Whether nothing is in a folder, or only the lock files that a deletion leaves."""
    try:
        return set(os.listdir(folder)) <= set(LOCKS)
    except OSError:
        return False


def is_profile_folder(path):
    return any(os.path.isfile(os.path.join(path, name)) for name in LOCKS)


def has_profile_folder(path):
    try:
        return any(is_folder(e) and is_profile_folder(e.path) for e in entries(path))
    except OSError:
        return False


def is_tagged(path):
    try:
        with open(os.path.join(path, "CACHEDIR.TAG"), "rb") as tag:
            return tag.read(len(TAG)) == TAG
    except OSError:
        return False


def is_build_folder(path):
    """.rustc_info.json is Cargo's alone. A CACHEDIR.TAG is not enough: Cargo's download caches and other programs write
    one too. And Cargo writes none into a folder that was there before the first build."""
    if os.path.isfile(os.path.join(path, RUSTC_INFO)):
        return True
    return is_tagged(path) and (has_profile_folder(path) or any(
        is_folder(e) and is_tagged(e.path) and has_profile_folder(e.path) for e in entries(path)))


def look_into(build):
    """The parts of a build folder, and the names in it that are neither a part nor one of Cargo's notes."""
    parts, others = [], []
    sources = any(os.path.lexists(os.path.join(build, name)) for name in ("Cargo.toml", ".git"))  # a project builds into itself

    def named(entry):
        """What a folder is when it is no profile, or None when nothing shows that Cargo made it."""
        if FLYCHECK.fullmatch(entry.name):
            return "flycheck"
        if entry.name == "tmp" and not sources:
            return "tmp"
        if entry.name in NAMED and any(re.fullmatch(NAMED[entry.name], name) for name in names_in(entry.path)):
            return entry.name
        return None

    def look(folder, prefix):
        found = entries(folder)
        guards = [e.path for e in found if is_folder(e) and is_profile_folder(e.path)]
        for e in found:
            name = prefix + e.name
            if not is_folder(e):
                if e.name not in NOTES:
                    others.append(e.path)
            elif e.path in guards:
                parts.append(Part(build, e.path, name, e.name, [e.path]))
                inner = os.path.join(e.path, "incremental")
                if is_real_folder(inner):
                    parts.append(Part(build, inner, name + "/incremental", "incremental", [e.path]))
            elif kind := named(e):
                parts.append(Part(build, e.path, name, kind, guards))
            elif not prefix and not os.path.isfile(os.path.join(e.path, RUSTC_INFO)) and has_profile_folder(e.path):
                look(e.path, name + "/")  # the folder of a target triple
            elif is_tagged(e.path) and all(n in NOTES for n in names_in(e.path)):
                pass  # what is left of one
            else:
                others.append(e.path)

    look(build, "")
    return parts, others


def search(folder, excluded=(), visit=lambda path: None, unread=None):
    """Every build folder in a folder, also one inside another, without following links."""
    skipped, stack = {os.path.normcase(p) for p in excluded}, [folder]
    if any(os.path.normcase(folder).startswith(os.path.join(p, "")) for p in skipped):
        return  # it lies in a folder that is left out
    while stack:
        here = stack.pop()
        if os.path.normcase(here) in skipped:
            continue
        visit(here)
        try:
            found = entries(here)
            if any(e.name in NOTES for e in found) and is_build_folder(here):
                yield here
                stack += reversed([p for p in look_into(here)[1] if is_real_folder(p)])
            else:
                stack += reversed([e.path for e in found if e.name not in NEVER_SEARCHED and is_folder(e)])
        except OSError:
            if unread is not None:
                unread.append(here)


def find_part(path):
    """The part that a path names, or None."""
    above = []
    while len(above) < 3 and os.path.dirname(path if not above else above[-1]) not in above + [path]:
        above.append(os.path.dirname(above[-1] if above else path))
    for here in reversed(above):  # the outermost first, because the folder of a target triple looks like a build folder too
        try:
            parts = look_into(here)[0] if is_build_folder(here) else []
        except OSError:
            continue
        for part in parts:
            if os.path.normcase(part.path) == os.path.normcase(path):
                return part
    return None


def stem(name):
    """The name of a finished file without its ending."""
    return name[:len(name) - len(next((s for s in SUFFIXES if name.endswith(s)), ""))]


def with_record(names, library=""):
    """Those of the names that come from one build by the look of it: a finished file, the .d file that Cargo writes beside it
    under exactly the same name, and what the compiler adds with _ for each -, such as planner_cli.pdb for planner-cli.exe.
    Any other .d file can be anyone's. `library` is what a library can have before its name."""
    same = {}
    for name in names:
        same.setdefault(stem(name).removeprefix(library), []).append(name)
    built = {s for s, group in same.items() if len({n.endswith(".d") for n in group}) == 2}
    added = {s.replace("-", "_") for s in built}
    return {n for s, group in same.items() for n in group if s in built or s in added and not n.endswith(".d")}


class Reader:
    """Reads what a part holds. Files with several names count once, and only when all of their names are in the part."""

    def __init__(self, step=lambda: None, running=()):
        """`step` is called for every name, and can end the reading with an exception."""
        self.step, self.running = step, running

    def read(self, part):
        self.content, self.links = Content(), Counter()
        self.found = []  # path, size, identity, number of names, last write
        inner = os.path.join(part.path, "incremental") + os.sep
        try:
            if part.is_profile:
                self.read_profile(part.path)
            elif part.kind == "incremental":
                self.read_output(part.path)
            else:
                self.walk(part.path)
            if part.kind in CHECKS:  # asked after the reading, so a check whose logs were read has ended or is found here
                self.content.problems += [f"a check writes its logs there now: {shown(e.path)}" for e in entries(part.path)
                                          if holds.is_running(e.path)]
        except OSError as error:
            problem = f"cannot be read: {shown(error.filename or part.path)}"
            self.content.problems.append(problem)
            if self.content.inner and (error.filename or "").startswith(inner[:-1]):
                self.content.inner.problems.append(problem)
        self.add_up(self.content, self.found)
        if self.content.inner:
            self.add_up(self.content.inner, [f for f in self.found if f[0].startswith(inner)])
        # Cargo's records go first. When the rest stays because someone stopped, Cargo sees that it has to build again.
        self.content.files.sort(key=lambda f: not {".fingerprint", "fingerprint"} & set(f[0][len(part.path):].split(os.sep)))
        return self.content

    def read_profile(self, folder):
        """What Cargo makes, by name. A finished file has its .d file beside it, or is a second name of a file in deps or
        build. Whatever else lies here, such as a program's own data or an installer, is not Cargo's."""
        doubtful = []
        for e in entries(folder):
            self.step()
            if e.name in LOCKS:
                self.content.locks.append(e.name)
            elif e.name in OUTPUT and is_folder(e):
                if e.name == "incremental":
                    self.content.inner = Content()
                self.read_output(e.path)
            else:
                doubtful.append(e)
        finished = with_record([e.name for e in doubtful if not is_folder(e) or e.name.endswith(".dSYM")])
        for e in doubtful:
            info = None if is_folder(e) or is_link(e) else os.stat(e.path)
            if e.name in finished or info and self.links[identity(info)]:
                self.take(e)
                if info and (e.name.endswith(".exe") if WINDOWS else stem(e.name) == e.name and info.st_mode & 0o111):
                    self.content.programs.append(e.name)
            else:
                self.keep(e)

    def read_output(self, folder):
        """One of the folders that Cargo makes in a profile folder. What goes are the names that Cargo and the compiler give."""
        kind, found = os.path.basename(folder), entries(folder)
        self.content.folders.append(folder)
        finished = with_record([e.name for e in found if not is_folder(e)], "lib") if kind in ("deps", "examples") else ()
        deeper = {"build": HASH, "incremental": SESSION}.get(kind)  # build/<package>/<hash>, incremental/<crate>/<session>
        for e in found:
            self.step()
            if MADE.fullmatch(e.name) or e.name in finished:
                self.take(e)
            elif deeper and is_folder(e):
                self.content.folders.append(e.path)
                for x in entries(e.path):
                    self.step()
                    self.take(x) if deeper.fullmatch(x.name) else self.keep(x)
            else:
                self.keep(e)

    def walk(self, folder):
        """Take in a folder with everything in it."""
        stack = [folder]
        while stack:
            here = stack.pop()
            self.content.folders.append(here)
            for e in entries(here):
                self.step()
                if is_folder(e):
                    stack.append(e.path)
                else:
                    self.take(e)

    def keep(self, entry):
        self.content.kept.append((entry.path, size_of(entry.path, self.step)))

    def take(self, entry):
        """Take in one name: a file, a folder with everything in it, or a link, which goes without the thing it leads to."""
        if is_folder(entry):
            self.walk(entry.path)
        elif is_link(entry):
            self.found.append((entry.path, 0, None, 1, 0.0))
        else:
            info = os.stat(entry.path)
            self.links[identity(info)] += 1
            self.found.append((entry.path, info.st_size, identity(info), info.st_nlink, info.st_mtime))

    def add_up(self, content, found):
        links = Counter(key for _, _, key, _, _ in found)
        left = Counter(links)
        for path, size, key, names, written in found:
            left[key] -= 1
            elsewhere = key is not None and names > links[key]
            comes_back = 0 if elsewhere or left[key] > 0 else size
            content.files.append((path, comes_back, elsewhere))
            content.size += comes_back
            content.newest = max(content.newest, written)
            if key in self.running:
                content.problems.append(f"a program is running from it: {shown(path)}")


def identity(info):
    return info.st_dev, info.st_ino


def size_of(path, step=lambda: None):
    """The size of a file, or of everything in a folder, as far as it can be read."""
    if not is_real_folder(path):
        try:
            return os.lstat(path).st_size
        except OSError:
            return 0
    total, stack = 0, [path]
    while stack:
        try:
            for e in entries(stack.pop()):
                step()
                if is_folder(e):
                    stack.append(e.path)
                else:
                    total += e.stat(follow_symlinks=False).st_size
        except OSError:
            pass
    return total


def running_programs():
    """The identities of the files of all programs that run now, as far as this account may know them. The identity also fits
    when the program was started by another name of the same file. macOS is not asked."""
    if WINDOWS:
        paths = windows_programs()
    else:
        paths = [f"/proc/{name}/exe" for name in os.listdir("/proc") if name.isdigit()] if os.path.isdir("/proc/self") else []
    found = set()
    for path in paths:
        try:
            found.add(identity(os.stat(path)))
        except OSError:
            pass  # it ended, or it belongs to another user
    return found


def windows_programs():
    import ctypes
    from ctypes import wintypes
    kernel = ctypes.WinDLL("kernel32")
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    kernel.CloseHandle.argtypes = (wintypes.HANDLE,)
    kernel.QueryFullProcessImageNameW.argtypes = (wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, wintypes.PDWORD)
    numbers, size = (wintypes.DWORD * 16384)(), wintypes.DWORD()
    kernel.K32EnumProcesses(numbers, ctypes.sizeof(numbers), ctypes.byref(size))
    for number in numbers[:size.value // ctypes.sizeof(wintypes.DWORD)]:
        process = kernel.OpenProcess(0x1000, False, number)  # the right to ask for little more than the name
        if process:
            name, length = ctypes.create_unicode_buffer(32768), wintypes.DWORD(32768)
            if kernel.QueryFullProcessImageNameW(process, 0, name, ctypes.byref(length)):
                yield name.value
            kernel.CloseHandle(process)


class Hold:
    """Cargo's locks on a part, for as long as the with block runs. A build that starts meanwhile waits."""

    def __init__(self, part):
        self.paths = [os.path.join(g, name) for g in part.guards for name in LOCKS]
        self.held = []

    def __enter__(self):
        try:
            for path in self.paths:
                self.take(path)
        except BaseException:
            self.__exit__()
            raise
        return self

    def take(self, path):
        try:
            handle = os.open(path, os.O_RDONLY)
        except FileNotFoundError:
            return
        self.held.append(handle)
        try:
            if WINDOWS:
                import msvcrt
                msvcrt.locking(handle, msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as error:
            if error.errno in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
                raise InUse("Cargo is working in it") from None
            raise InUse(f"its lock cannot be checked: {error.strerror}") from None

    def __exit__(self, *_):
        while self.held:
            os.close(self.held.pop())


def in_use(part):
    """Why the part cannot be deleted now, or None. Asks twice, because another listing holds the locks for a moment too."""
    for pause in (0.1, 0):
        try:
            with Hold(part):
                return None
        except (InUse, OSError) as error:
            reason = str(error)
        time.sleep(pause)
    return reason


def out_of_sight(path):
    """Why the locks of the programs that build here cannot be seen, or None. Windows and WSL do not see each other's."""
    if WINDOWS and re.match(r"\\\\(?:\?\\UNC\\)?wsl(?:\$|\.localhost)\\", path, re.I):
        return "it lies in WSL, and Windows does not see the locks of programs there; run the script inside WSL"
    if os.environ.get("WSL_DISTRO_NAME") and re.match(r"/mnt/[a-z]/", path):
        return "it lies on a Windows drive, and WSL does not see the locks of Windows programs; run the script on Windows"
    return None
