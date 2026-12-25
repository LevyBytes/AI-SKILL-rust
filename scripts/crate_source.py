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
nothing and changes nothing: a crate that is not on this computer yet needs `cargo fetch` first.

Exit status 0 means something was found, 1 that nothing matched, 2 that the crate cannot be named or read.
"""
from __future__ import annotations

import argparse
import fnmatch
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cargo_runs as cargo  # noqa: E402

WORDS = r"(?:default |const |async |safe |unsafe |extern(?: \"[^\"]*\")? )*"
KINDS = r"(?:fn|struct|enum|union|trait|type|const|static|mod|macro) \w+"
PUBLIC = re.compile(rf"\s*pub {WORDS}{KINDS}|\s*macro_rules! \w+")
ANY = re.compile(rf"\s*(?:pub(?:\([^)]*\))? )?{WORDS}{KINDS}|\s*macro_rules! \w+")
OWNER = re.compile(r"(?:unsafe )?impl\b|(?:pub(?:\([^)]*\))? )?(?:unsafe )?trait \w+")
SKIPPED = {".git", "node_modules"}
MAX_WIDTH = 220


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
    same = [p for p in about["packages"] if p["name"].replace("-", "_") == name.replace("-", "_")]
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


def source_files(folder, pattern, target):
    """Name and lines of each text file of a crate. Folders with build results are left out."""
    for here, folders, names in os.walk(folder):
        here = Path(here)
        folders[:] = sorted(f for f in folders if f not in SKIPPED and here / f != target
                            and not (here / f / "CACHEDIR.TAG").is_file())
        for name in sorted(names):
            path = (here / name).relative_to(folder).as_posix()
            if name.endswith((".rs", ".toml", ".md")) and (not pattern or fnmatch.fnmatch(path, pattern)):
                yield path, (here / name).read_text(encoding="utf-8", errors="replace").split("\n")


def search(files, pattern):
    for name, lines in files:
        for number, line in enumerate(lines, 1):
            if pattern.search(line):
                yield f"{name}:{number}: {line.strip()}"


def items(files, pattern, private):
    """Item headings as the source writes them, joined to one line, under the impl or trait that holds them."""
    kind = ANY if private else PUBLIC
    for name, lines in files:
        owner = ""
        if not name.endswith(".rs"):
            continue
        for i, line in enumerate(lines):
            if line[:1].isalpha() and not line.startswith("where"):
                owner = heading(lines, i) if OWNER.match(line) else ""
            if kind.match(line):
                text = heading(lines, i)
                if pattern is None or pattern.search(text):
                    held = f"   [{owner}]" if owner and line[:1].isspace() else ""
                    yield f"{name}:{i + 1}: {text}{held}"


def heading(lines, at):
    """An item's text up to its body or its end, on one line."""
    parts = []
    for line in lines[at:at + 14]:
        code = re.split(r"(?:^|\s)//", line, maxsplit=1)[0].strip()  # the // of a link in a text has no space before it
        end = re.search(r"\{\s*$|\{[^}]*\}?\s*$|;\s*$", code)
        parts.append(code[:end.start()].strip() if end else code)
        if end or re.search(r"(?:struct|macro_rules!) ", parts[0]) and code.endswith(")"):
            break
    return re.sub(r"\s+", " ", " ".join(p for p in parts if p)).replace("( ", "(").replace(", )", ")")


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
    a = p.parse_args()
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
        files = source_files(folder, a.file, Path(about["target_directory"]))
        found = list(items(files, pattern, a.private) if a.items else search(files, pattern))
    except re.error as error:
        print(f"crate_source cannot run: the pattern is not a regular expression: {error}", file=sys.stderr)
        return 2
    except (cargo.Refusal, OSError) as error:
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
