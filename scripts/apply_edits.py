#!/usr/bin/env python3
"""Replace exact text in several files at once: every edit fits, or no file changes.

Usage:
  python apply_edits.py EDITS.json [--root DIR] [--check]
  python apply_edits.py - < EDITS.json

EDITS.json is a list of edits, applied in order:
  [{"file": "src/lib.rs", "old": "fn old_name(", "new": "fn new_name("},
   {"file": "src/main.rs", "old": "old_name(", "new": "new_name(", "count": 3}]

"old" must occur exactly "count" times, once unless given. File names are relative to --root, the current folder unless
given, and must stay inside it. A file keeps its line endings: write "old" and "new" with plain newlines either way.
When an edit does not fit, the closest place in the file is shown. --check says whether the edits fit and writes nothing.

Exit status 0 means all edits were applied, or fit with --check; 1 that an edit does not fit, 2 that the input cannot
be used or a file cannot be written. With 1 and 2 no file was changed. 3 means that writing failed halfway and a file
could not be put back; the message names it and the file that holds its text before the edits.
"""
from __future__ import annotations

import argparse
import ctypes
import difflib
import errno
import json
import os
import re
import shutil
import sys
import time
import uuid
from bisect import bisect_left, bisect_right
from dataclasses import dataclass, field
from pathlib import Path


OLD = ".before"  # the ending of a file that has moved aside
NEW = ".new"  # the ending of a new text that waits for its name


class Refusal(ValueError):
    """The input cannot be used; no file was changed."""


class Unfinished(OSError):
    """Writing failed halfway, and a file could not be put back."""


@dataclass
class Change:
    path: Path
    before: bytes
    text: str
    marks: list[int] = field(default_factory=list)  # where the edits stand in the new text

    @property
    def after(self):
        return self.text.encode("utf-8", "surrogateescape")

    @property
    def lines(self):
        lines, line, last = [], 1, 0
        for at in sorted(self.marks):
            line += self.text.count("\n", last, at)
            last = at
            lines += [line] if lines[-1:] != [line] else []
        return lines


def read_edits(text):
    try:
        edits = json.loads(text)
    except ValueError as error:
        raise Refusal(f"the edits are not valid JSON: {error}") from None
    try:
        json.dumps(edits, ensure_ascii=False).encode()
    except UnicodeEncodeError:
        raise Refusal("the edits hold half a character (a lone surrogate), which no file can hold") from None
    if not isinstance(edits, list) or not edits:
        raise Refusal("the edits must be a list with at least one edit")
    for i, e in enumerate(edits, 1):
        if not isinstance(e, dict) or not all(isinstance(e.get(k), str) for k in ("file", "old", "new")):
            raise Refusal(f'edit {i} needs "file", "old" and "new", each a string')
        extra = set(e) - {"file", "old", "new", "count"}
        if extra:
            raise Refusal(f"edit {i} has an unknown field: {', '.join(sorted(extra))}")
        if not e["old"]:
            raise Refusal(f'edit {i} has an empty "old"')
        if "\0" in e["file"]:
            raise Refusal(f"edit {i} has a file name with a NUL character")
        if type(e.get("count", 1)) is not int or e.get("count", 1) < 1:
            raise Refusal(f'edit {i}: "count" must be a whole number of at least 1')
    return edits


def plan(edits, root):
    """The changes the edits make, and what is wrong with those that do not fit. Reads files and writes none."""
    root, changes, problems = Path(root).resolve(), {}, []
    for i, e in enumerate(edits, 1):
        try:
            path = (root / e["file"]).resolve()
        except RuntimeError:  # before Python 3.13; later the reading fails
            problems.append(f"edit {i}, {e['file']}: cannot be read (its links lead in a circle)")
            continue
        if not path.is_relative_to(root):
            raise Refusal(f"edit {i}: {e['file']} is outside {root}")
        if path not in changes:
            try:
                before = path.read_bytes()
            except OSError as error:
                problems.append(f"edit {i}, {e['file']}: cannot be read ({error.strerror})")
                continue
            if not os.access(path, os.W_OK):
                problems.append(f"edit {i}, {e['file']}: the file is read-only")
                continue
            changes[path] = Change(path, before, before.decode("utf-8", "surrogateescape"))
        change, wanted = changes[path], e.get("count", 1)
        found = places(change.text, e["old"])
        if len(found) != wanted:
            counted = " (lines counted after the edits before it)" if change.marks else ""
            problems.append(f"edit {i}, {e['file']}{counted}: " + misfit(change.text, e["old"], found, wanted))
        elif plain(e["old"]) == plain(e["new"]):
            problems.append(f"edit {i}, {e['file']}: old and new are the same")
        else:
            replace(change, found, e["new"])
    return [c for c in changes.values() if c.after != c.before], problems


def plain(text):
    return text.replace("\r\n", "\n")


def places(text, old):
    """Start and end of each place where the old text stands, with either form of line ending. It is looked for in the text
    with plain newlines, where a search takes little time whatever repeats in it; then each place is moved past the carriage
    returns before it."""
    old, flat, found, at = plain(old), plain(text), [], 0
    while (at := flat.find(old, at)) >= 0:
        found.append((at, at + len(old)))
        at += len(old)
    returns = [m.start() - i for i, m in enumerate(re.finditer("\r\n", text))] if found else []
    return [(start + bisect_left(returns, start), end + bisect_left(returns, end)) for start, end in found]


def replace(change, found, new):
    text = change.text
    windows = text.count("\r\n") * 2 > text.count("\n")
    pieces, last, starts, moves, moved = [], 0, [], [0], 0
    for start, end in found:
        inside = text[start:end]
        form = plain(new).replace("\n", "\r\n") if "\r\n" in inside or ("\n" not in inside and windows) else plain(new)
        starts.append(start + moved)
        moved += len(form) - (end - start)
        moves.append(moved)
        pieces += [text[last:start], form]
        last = end
    change.text = "".join([*pieces, text[last:]])
    ends = [end for _, end in found]
    for i, mark in enumerate(change.marks):  # an earlier edit moves with the text, or to the start of what replaced it
        passed = bisect_right(ends, mark)
        change.marks[i] = min(mark, found[passed][0] if passed < len(found) else mark) + moves[passed]
    change.marks += starts


def misfit(text, old, found, wanted):
    """Why an edit does not fit: the other places it stands, or the closest place when there is none."""
    if found:
        lines = ", ".join(str(text.count("\n", 0, at) + 1) for at, _ in found[:12])
        return f"old text found {len(found)} times instead of {wanted}, on lines {lines}"
    have, want = plain(text).split("\n"), plain(old).strip("\n").split("\n")
    starts = [i for i, line in enumerate(have) if line.strip() == want[0].strip()]
    if not starts:
        near = difflib.get_close_matches(want[0], dict.fromkeys(have), 1, 0.7)
        starts = [have.index(near[0])] if near else []
    if not starts:
        return f"old text not found; no line is close to its first line, {want[0].strip()[:90]!r}"
    same = equal_lines(want, have)
    best = max(starts, key=same.__getitem__)
    n = same[best]
    if n == len(want):
        return f"old text not found; its lines stand at line {best + 1}, but with other characters before or after them"
    there = have[best + n] if best + n < len(have) else "(end of the file)"
    spaces = " only in its spaces" if there.strip() == want[n].strip() else ""
    return (f"old text not found; the closest place starts at line {best + 1} and differs{spaces} at line {best + n + 1}\n"
            f"    file: {there[:160]!r}\n    old:  {want[n][:160]!r}")


def equal_lines(want, have):
    """For each line of a file, how many lines from there on equal the wanted ones. Looks at each line about once (the Z
    algorithm), because a file can repeat the same line thousands of times."""
    lines = [*want, None, *have]
    same, left, right = [0] * len(lines), 0, 0
    for i in range(1, len(lines)):
        n = min(right - i, same[i - left]) if i < right else 0
        while i + n < len(lines) and lines[n] == lines[i + n]:
            n += 1
        same[i] = n
        if i + n > right:
            left, right = i, i + n
    return same[len(want) + 1:]


def write(changes):
    """Write every file or none. The new texts go to temporary files first; then each one changes places with its file.
    When one fails, all change back. Returns the old files that could not be deleted at the end."""
    ready, begun = [], []
    try:
        for c in changes:
            ready.append(str(beside(c.path, c.after, c.path)))
            give_name(ready[-1], ready[-1] + NEW)  # a file system that cannot do this must say so before any file has moved
            ready[-1] += NEW
        for c, name in zip(changes, ready):
            begun.append((c, name + OLD))
            exchange(c.path, c.before, name)
        for c, old in begun:  # a program that has the file open can write into it after it has moved aside
            if Path(old).read_bytes() != c.before:
                raise OSError(f"{c.path} changed in the meantime")
    except BaseException as error:
        left = [problem for c, old in reversed(begun) if (problem := change_back(c, old))]
        if left:
            raise Unfinished("\n".join([str(error) or type(error).__name__, *left])) from error
        raise
    else:
        return [name + OLD for name in ready if not remove(name + OLD)]
    finally:
        for name in ready:
            remove(name)


def keep_access(path, new):
    """Give a new file the owner and the access rights of the one it replaces, as far as the system lets us."""
    try:
        if hasattr(os, "chown"):
            now = path.stat()
            os.chown(new, now.st_uid, now.st_gid)
    except PermissionError:
        pass  # only root can give files away
    try:
        shutil.copymode(path, new)
    except PermissionError:
        pass  # a Windows drive under WSL keeps its own access rights


def exchange(path, expected, new):
    """Put the file `new` in the place of `path`. The old file moves aside first and is compared only then, so a change that
    someone saves at the last moment is seen, and nothing is ever overwritten. The old file stays there as `new` + OLD; after
    an error it is there only when it could not go back."""
    old = str(new) + OLD
    try:
        patiently(os.rename, path, old)
        if Path(old).read_bytes() != expected:
            raise OSError(f"{path} changed in the meantime")
        give_name(new, path)
    except BaseException:
        if os.path.lexists(old):
            try:
                give_name(old, path)
            except OSError:
                pass
        raise


def give_name(file, path):
    """Rename a file, but never over another one."""
    if os.name == "nt":
        patiently(os.rename, file, path)  # refuses a name that exists
        return
    try:
        os.link(file, path)  # refuses it too, which rename does not do here
    except FileExistsError:
        raise
    except OSError as error:  # such as a file system without hard links
        if not rename_new(file, path):
            raise OSError(error.errno, f"{error.strerror}; this file system cannot rename a file without the risk of overwriting another "
                                       "one", str(path)) from None
    else:
        os.unlink(file)


def rename_new(file, path):
    """Rename a file in one step that fails when the new name exists. Linux can do that on most drives without hard links too.
    Returns False where the system or the file system has no such step."""
    call = getattr(ctypes.CDLL(None, use_errno=True), "renameat2", None)
    if not call:
        return False
    if call(-100, os.fsencode(file), -100, os.fsencode(path), 1) == 0:  # both names as they stand; 1 means: replace no file
        return True
    code = ctypes.get_errno()
    if code in (errno.EINVAL, errno.ENOSYS):
        return False
    raise OSError(code, os.strerror(code), str(path))


def beside(path, data, like=None):
    """Write a new file with a name of its own beside `path`. Only this account can read it, until it gets the access rights
    of the file `like`. Returns it."""
    new = path.with_name(f"{path.name}.{uuid.uuid4().hex[:12]}.tmp")
    try:
        with open(new, "xb", opener=lambda name, flags: os.open(name, flags, 0o600)) as out:
            out.write(data)
        if like:
            keep_access(like, new)
    except BaseException:
        remove(new)
        raise
    return new


def create(path, data, like=None):
    """Write a file that is not there: whole or not at all, and never over one that appears in the meantime."""
    new = beside(path, data, like)
    try:
        give_name(new, path)
    finally:
        remove(new)


def change_back(change, old):
    """Give a changed file its old text again, when that is still aside. Returns what went wrong, or None."""
    try:
        os.lstat(old)
    except FileNotFoundError:
        return None  # it was never changed, or is back already
    except OSError as error:
        return f"{change.path} cannot be looked at ({error}); when its text is not the one from before the edits, that one is in {old}"
    try:
        exchange(change.path, change.after, old)
        remove(old + OLD)
    except OSError as error:
        newer = f", and a newer one in {old + OLD}" if os.path.lexists(old + OLD) else ""
        return f"{change.path} was not put back ({error}); its text before the edits is in {old}{newer}"
    return None


def patiently(action, *names):
    """Do something with a file that another program, such as a virus scanner, can hold for a moment on Windows. WSL meets the
    same on a Windows drive."""
    for wait in (0.05, 0.2, 0.5) if os.name == "nt" or os.environ.get("WSL_DISTRO_NAME") else ():
        try:
            return action(*names)
        except PermissionError:
            time.sleep(wait)
    return action(*names)


def remove(name):
    """Delete a temporary file. Returns whether it is gone."""
    try:
        patiently(os.unlink, name)
    except FileNotFoundError:
        pass
    except OSError:
        return False
    return True


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("edits", metavar="EDITS.json", help="the file with the edits, or - to read them from standard input")
    p.add_argument("--root", type=Path, default=Path("."), metavar="DIR", help="the folder that file names start from")
    p.add_argument("--check", action="store_true", help="say whether the edits fit; write nothing")
    a = p.parse_args()
    try:
        data = sys.stdin.buffer.read() if a.edits == "-" else Path(a.edits).read_bytes()
        edits = read_edits(data.decode("utf-8-sig"))
        changes, problems = plan(edits, a.root)
        if problems:
            print("\n".join(problems))
            print(f"no file was changed: {len(problems)} of {len(edits)} edits do not fit")
            return 1
        left = [] if a.check else write(changes)
    except Unfinished as error:
        print(f"apply_edits stopped halfway: {error}", file=sys.stderr)
        return 3
    except (Refusal, OSError, UnicodeDecodeError, RuntimeError) as error:
        print(f"apply_edits cannot run, no file was changed: {error}", file=sys.stderr)
        return 2
    for c in changes:
        at = c.lines
        lines = ", ".join(map(str, at[:12])) + (", ..." if len(at) > 12 else "")
        print(f"{c.path.relative_to(a.root.resolve()).as_posix()}: line{'s' * (len(at) > 1)} {lines}")
    if left:
        print(f"these files with the text before the edits could not be deleted: {', '.join(left)}")
    done = "fits" if a.check else "applied"
    print(f"{done}: {len(edits)} edit{'s' * (len(edits) != 1)} in {len(changes)} file{'s' * (len(changes) != 1)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
