#!/usr/bin/env python3
"""Open a crate's source in the version a project really uses: search it, or list its public items.

Usage:
  python crate_source.py serde_json                       the version, its folder and who needs it
  python crate_source.py serde_json "fn from_str"         search its files with a regular expression
  python crate_source.py serde_json --items               list its public functions, types, traits and macros
  python crate_source.py serde_json --items from_         the public items whose line matches
  python crate_source.py windows@0.62.2 --items --file "*Scanners*"
  python crate_source.py my_crate --items --private       a crate of the workspace, with its private items

Cargo itself names the version and the folder, so registry, Git, path and vendored crates all work. The script downloads
nothing and changes nothing: a crate that is not on this computer yet needs `cargo fetch` first. Cargo reads the project's
configuration for this and can start a program that it names, such as a rustc wrapper. So use the script only on a project
that you would build.

Exit status 0 means something was found, 1 that nothing matched, 2 that the crate cannot be named or read.
"""
from __future__ import annotations

import argparse
import fnmatch
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the skill's folder
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cargo_runs as cargo  # noqa: E402

# The words of an item can stand on lines of their own, also because a comment between them has become spaces.
WORDS = r'(?:(?:default|const|async|gen|safe|unsafe|auto|extern(?:\s*"[^"]*")?)\s+)*'
NAMED = r"(?P<kind>fn|struct|enum|union|trait|type|const|static|mod|macro)\s+\w+"
START = r"(?:^|(?<=[;{}\]]))[ \t]*"  # an item starts a line, or follows another item or an attribute
ITEM = rf"(?P<macro>macro_rules!\s*(?:r#)?\w+)|(?P<pub>pub(?:\s*\([^)]*\))?\s+)?{WORDS}(?:{NAMED}|(?P<impl>impl)\b)"
TOKEN = re.compile(rf"[{{}}]|{START}(?P<item>{ITEM})", re.M)
NOISE = re.compile(r"""//[^\n]*|/\*|\b(?:b|c)?r(?P<hashes>#*)"|"|'(?:[^'\\\n]|\\(?:u\{[^}\n]*\}|x..|[^\n]))'""")
STRING = re.compile(r'[^"\\]*(?:\\.[^"\\]*)*"?', re.S)
SKIPPED = {".git", "node_modules"}
MAX_WIDTH = 220


@dataclass
class Scope:
    """What an open brace belongs to."""
    kind: str
    heading: str
    public: bool


def packages(project, toolchain=None):
    """Every package cargo resolved for the project, for all targets or, when some are not downloaded, for this one."""
    try:
        return cargo.metadata(project, "--frozen", toolchain=toolchain)
    except cargo.Refusal as first:
        try:
            host = cargo.host(project, toolchain)
            return cargo.metadata(project, "--frozen", "--filter-platform", host, toolchain=toolchain)
        except cargo.Refusal:
            raise cargo.Refusal(f"{first}\nRun `cargo fetch` in the project first; this script downloads nothing.") from None


def choose(about, wanted):
    """The package a name means. With several versions, the one the workspace itself asks for."""
    name, _, version = wanted.partition("@")
    same = [p for p in about["packages"] if p["name"] == name] or [p for p in about["packages"]
                                                                  if p["name"].replace("-", "_") == name.replace("-", "_")]
    if version:
        same = [p for p in same if p["version"] == version]
    if not same:
        close = sorted({p["name"] for p in about["packages"] if name.replace("-", "_") in p["name"].replace("-", "_")})[:12]
        raise cargo.Refusal(f"the project does not use {wanted}" + (f"; it uses {', '.join(close)}" if close else ""))
    members = set(about["workspace_members"])
    direct = {d["pkg"] for n in (about.get("resolve") or {}).get("nodes", []) if n["id"] in members for d in n["deps"]}
    near = [p for p in same if p["id"] in direct | members]
    if len(same) > 1 and len(near) != 1:
        listed = "\n".join(f"  {p['name']}@{p['version']}  needed by {needed_by(about, p)}" for p in near or same)
        raise cargo.Refusal(f"the project uses {len(near or same)} versions; name one:\n{listed}")
    return (near or same)[0], [p for p in same if p is not (near or same)[0]]


def needed_by(about, package):
    """The packages that depend on this one."""
    names = {p["id"]: f"{p['name']} {p['version']}" for p in about["packages"]}
    nodes = (about.get("resolve") or {}).get("nodes", [])
    users = sorted(names[n["id"]] for n in nodes if any(d["pkg"] == package["id"] for d in n["deps"]))
    return ", ".join(users[:6]) + (f" and {len(users) - 6} more" if len(users) > 6 else "") or "the workspace"


def source_files(folder, pattern, target, left_out):
    """Name and text of each text file of a crate. Folders with build results are left out, and so are links to files outside
    the crate, whose text is not the crate's; their names go to left_out."""
    def refuse(error):
        raise error

    def leads_out(path):
        try:
            return not path.resolve().is_relative_to(inside)
        except RuntimeError:  # its links lead in a circle, and so to no file; Python 3.13 and later say no more than that
            return False
    inside = folder.resolve()
    for here, folders, names in os.walk(folder, onerror=refuse):
        here = Path(here)
        left_out += [f"{(here / f).relative_to(folder).as_posix()}/" for f in sorted(folders)
                     if (here / f).is_symlink() and leads_out(here / f)]
        folders[:] = sorted(f for f in folders if f not in SKIPPED and here / f != target
                            and not (here / f / "CACHEDIR.TAG").is_file())
        for name in sorted(names):
            file = here / name
            path = file.relative_to(folder).as_posix()
            if not name.endswith((".rs", ".toml", ".md")) or (pattern and not fnmatch.fnmatch(path, pattern)):
                continue
            if leads_out(file):
                left_out.append(path)
            elif file.is_file():
                yield path, file.read_text(encoding="utf-8", errors="replace")


def search(files, pattern):
    for name, text in files:
        for number, line in enumerate(text.split("\n"), 1):
            if pattern.search(line):
                yield f"{name}:{number}: {line.strip()}"


def spaces(text):
    return re.sub(r"[^\n]", " ", text)


def without_noise(text):
    """The text twice, each as long as before: with spaces for comments, and with spaces for comments, strings and characters,
    so that a brace or a word in one of them is not taken for code."""
    plain, code, at = [], [], 0
    while found := NOISE.search(text, at):
        start, end = found.span()
        if found[0] == "/*":
            depth = 1
            while depth and (mark := re.compile(r"/\*|\*/").search(text, end)):  # comments can hold comments
                depth += 1 if mark[0] == "/*" else -1
                end = mark.end()
            end = len(text) if depth else end
        elif found["hashes"] is not None:
            close = text.find('"' + found["hashes"], end)
            end = len(text) if close < 0 else close + 1 + len(found["hashes"])
        elif found[0] == '"':
            end = STRING.match(text, end).end()
        piece = text[start:end]
        comment = piece.startswith(("//", "/*"))
        quoted = piece.startswith('"') and len(piece) > 1
        plain += [text[at:start], spaces(piece) if comment else piece]
        code += [text[at:start], f'"{spaces(piece[1:-1])}"' if quoted else spaces(piece)]
        at = end
    return "".join([*plain, text[at:]]), "".join([*code, text[at:]])


def end_of_heading(code, at):
    """Where an item's body or its end stands: the first { or ; that no other bracket encloses. Between < and > a brace holds
    the value of a const argument, as in Buffer<{ N + 1 }>. A < can also compare or shift, but only in the value of a const or
    static, which ends with a ; in any case."""
    depth = angles = 0
    for mark in re.compile(r"->|[()\[\]{};<>]").finditer(code, at):
        if mark[0] in "([":
            depth += 1
        elif mark[0] in ")]":
            depth -= 1
        elif depth > 0:
            depth += {"{": 1, "}": -1}.get(mark[0], 0)
        elif mark[0] == "<":
            angles += 1
        elif mark[0] == ">":
            angles -= angles > 0
        elif mark[0] == "{" and angles:
            depth += 1
        elif mark[0] != "->":
            return mark.start()
    return len(code)


def items(files, pattern, private):
    """Item headings as the source writes them, joined to one line, under the impl or trait that holds them."""
    for name, text in files:
        if not name.endswith(".rs"):
            continue
        plain, code = without_noise(text)
        scopes, at, line, counted = [], 0, 1, 0
        while found := TOKEN.search(code, at):
            at = found.end()
            if found[0] == "{":
                scopes.append(None)  # a macro call or a block; what it holds counts as if the brace were not there
                continue
            if found[0] == "}":
                if scopes:
                    scopes.pop()
                continue
            start = found.start("item")
            kind = found["kind"] or ("impl" if found["impl"] else "macro_rules")
            end = at if kind == "macro_rules" else end_of_heading(code, at)
            heading = tidy(plain[start:end])
            named = [s for s in scopes if s]
            holder = named[-1] if named and named[-1].kind in ("impl", "trait") else None
            if kind == "macro_rules":  # an exported one belongs to the crate wherever it stands, but not when another macro makes it
                public = is_public(found, kind, code, holder) and all(s.kind not in ("macro_rules", "macro") for s in named)
            else:
                public = is_public(found, kind, code, holder) and all(s.kind in ("impl", "trait", "mod") for s in named)
            if kind != "impl" and (private or public) and (pattern is None or pattern.search(heading)):
                line += code.count("\n", counted, start)
                counted = start
                yield f"{name}:{line}: {heading}" + (f"   [{holder.heading}]" if holder else "")
            at = end_of_heading(code, end) if kind == "macro_rules" else end
            if code[at:at + 1] == "{":
                scopes.append(Scope(kind, heading, public))
            at += 1


def is_public(found, kind, code, holder):
    if kind == "macro_rules":  # public only with #[macro_export] among the attributes in front of it
        start = found.start("item")
        return "macro_export" in code[max(code.rfind(mark, 0, start) for mark in ";{}") + 1:start]
    if holder and holder.kind == "trait" and not found["pub"]:
        return holder.public
    return (found["pub"] or "").strip() == "pub"


def tidy(text):
    text = re.sub(r"\s+", " ", text).strip().rstrip(" ,=")
    return text.replace("( ", "(").replace(", )", ")").replace(" )", ")")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("crate", metavar="CRATE[@VERSION]")
    p.add_argument("pattern", nargs="?", help="a regular expression, looked for in each line")
    p.add_argument("--items", action="store_true", help="list public items instead of searching all text")
    p.add_argument("--private", action="store_true", help="with --items: list private items too")
    p.add_argument("--file", metavar="GLOB", help='only files whose path in the crate matches, such as "src/de*"')
    p.add_argument("-i", "--ignore-case", action="store_true")
    p.add_argument("--limit", type=int, default=80, metavar="N", help="lines to print; default 80")
    p.add_argument("--project", type=Path, default=Path("."), metavar="DIR", help="the project's folder; default: this one")
    p.add_argument("--toolchain", metavar="NAME", help="the rustup toolchain, such as nightly")
    a = p.parse_intermixed_args()  # so that the pattern can also follow --items
    try:
        if not a.project.is_dir():
            raise cargo.Refusal(f"{a.project} is not a folder")
        pattern = re.compile(a.pattern, re.I if a.ignore_case else 0) if a.pattern else None
        about = packages(a.project.resolve(), a.toolchain)
        package, others = choose(about, a.crate)
        folder = Path(package["manifest_path"]).parent
        print(f"{package['name']} {package['version']}  {folder}")
        print(f"needed by {needed_by(about, package)}")
        if others:
            print(f"other versions in the project: {', '.join(o['version'] for o in others)}")
        if not pattern and not a.items:
            return 0
        left_out = []
        files = source_files(folder, a.file, Path(about["target_directory"]), left_out)
        found = list(items(files, pattern, a.private) if a.items else search(files, pattern))
        if left_out:
            print(f"left out, because they are links that lead out of the crate: {', '.join(left_out)}")
    except re.error as error:
        print(f"crate_source cannot run: the pattern is not a regular expression: {error}", file=sys.stderr)
        return 2
    except (cargo.Refusal, OSError, RuntimeError) as error:
        print(f"crate_source cannot run: {error}", file=sys.stderr)
        return 2
    print()
    for line in found[:a.limit]:
        print(line if len(line) <= MAX_WIDTH else line[:MAX_WIDTH] + " ...")
    if len(found) > a.limit:
        print(f"... {len(found) - a.limit} more; narrow the pattern, use --file or raise --limit")
    if not found:
        print("nothing matched")
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main())
