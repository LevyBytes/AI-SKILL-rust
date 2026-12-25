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
be used. With 1 and 2 no file was changed.
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import shutil
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path


class Refusal(ValueError):
    """The input cannot be used; no file was changed."""


@dataclass
class Change:
    path: Path
    before: bytes
    text: str
    lines: list[int] = field(default_factory=list)  # where the edits stand in the new text

    @property
    def after(self):
        return self.text.encode("utf-8", "surrogateescape")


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
        if type(e.get("count", 1)) is not int or e.get("count", 1) < 1:
            raise Refusal(f'edit {i}: "count" must be a whole number of at least 1')
    return edits


def plan(edits, root):
    """The changes the edits make, and what is wrong with those that do not fit. Reads files and writes none."""
    root, changes, problems = Path(root).resolve(), {}, []
    for i, e in enumerate(edits, 1):
        path = (root / e["file"]).resolve()
        if not path.is_relative_to(root):
            raise Refusal(f"edit {i}: {e['file']} is outside {root}")
        if path not in changes:
            try:
                before = path.read_bytes()
            except OSError as error:
                problems.append(f"edit {i}, {e['file']}: cannot be read ({error.strerror})")
                continue
            changes[path] = Change(path, before, before.decode("utf-8", "surrogateescape"))
        change, wanted = changes[path], e.get("count", 1)
        found = places(change.text, e["old"])
        if len(found) != wanted:
            problems.append(f"edit {i}, {e['file']}: " + misfit(change.text, e["old"], found, wanted))
        elif plain(e["old"]) == plain(e["new"]):
            problems.append(f"edit {i}, {e['file']}: old and new are the same")
        else:
            replace(change, found, e["new"])
    return [c for c in changes.values() if c.after != c.before], problems


def plain(text):
    return text.replace("\r\n", "\n")


def places(text, old):
    """Start and end of each place where the old text stands, with either form of line ending."""
    return [m.span() for m in re.finditer("\r?\n".join(map(re.escape, plain(old).split("\n"))), text)]


def replace(change, found, new):
    text = change.text
    windows = text.count("\r\n") * 2 > text.count("\n")
    pieces, last, starts, moved = [], 0, [], 0
    for start, end in found:
        inside = text[start:end]
        form = plain(new).replace("\n", "\r\n") if "\r\n" in inside or ("\n" not in inside and windows) else plain(new)
        starts.append(start + moved)
        moved += len(form) - (end - start)
        pieces += [text[last:start], form]
        last = end
    change.text = "".join([*pieces, text[last:]])
    change.lines += [change.text.count("\n", 0, at) + 1 for at in starts]


def misfit(text, old, found, wanted):
    """Why an edit does not fit: the other places it stands, or the closest place when there is none."""
    if found:
        lines = ", ".join(str(text.count("\n", 0, at) + 1) for at, _ in found[:12])
        return f"old text found {len(found)} times instead of {wanted}, on lines {lines}"
    have, want = plain(text).split("\n"), plain(old).strip("\n").split("\n")
    starts = [i for i, line in enumerate(have) if line.strip() == want[0].strip()]
    if not starts:
        near = difflib.get_close_matches(want[0], have, 1, 0.7)
        starts = [have.index(near[0])] if near else []
    if not starts:
        return f"old text not found; no line is close to its first line, {want[0].strip()[:90]!r}"

    def same(at):
        n = 0
        while n < len(want) and at + n < len(have) and have[at + n] == want[n]:
            n += 1
        return n
    best = max(starts, key=same)
    n = same(best)
    if n == len(want):
        return f"old text not found; its lines stand at line {best + 1}, but with other characters before or after them"
    there = have[best + n] if best + n < len(have) else "(end of the file)"
    spaces = " only in its spaces" if there.strip() == want[n].strip() else ""
    return (f"old text not found; the closest place starts at line {best + 1} and differs{spaces} at line {best + n + 1}\n"
            f"    file: {there[:160]!r}\n    old:  {want[n][:160]!r}")


def write(changes):
    """Write every file or none. The new texts go to temporary files first; then they take the files' places."""
    ready, done = [], []
    try:
        for c in changes:
            handle, name = tempfile.mkstemp(dir=c.path.parent, prefix=c.path.name + ".", suffix=".tmp")
            ready.append(name)
            with os.fdopen(handle, "wb") as out:
                out.write(c.after)
            try:
                shutil.copymode(c.path, name)
            except PermissionError:
                pass  # a Windows drive under WSL keeps its own access rights
        for c, name in zip(changes, ready):
            if c.path.read_bytes() != c.before:
                raise OSError(f"{c.path} changed while the edits were being applied")
            os.replace(name, c.path)
            done.append(c)
    except BaseException:
        for c in done:
            c.path.write_bytes(c.before)
        raise
    finally:
        for name in ready:
            Path(name).unlink(missing_ok=True)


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
        if not a.check:
            write(changes)
    except (Refusal, OSError, UnicodeDecodeError) as error:
        print(f"apply_edits cannot run, no file was changed: {error}", file=sys.stderr)
        return 2
    for c in changes:
        lines = ", ".join(map(str, sorted(c.lines)[:12])) + (", ..." if len(c.lines) > 12 else "")
        print(f"{c.path.relative_to(a.root.resolve()).as_posix()}: line{'s' * (len(c.lines) > 1)} {lines}")
    done = "fits" if a.check else "applied"
    print(f"{done}: {len(edits)} edit{'s' * (len(edits) != 1)} in {len(changes)} file{'s' * (len(changes) != 1)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
