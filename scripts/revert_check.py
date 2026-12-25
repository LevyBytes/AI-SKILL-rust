#!/usr/bin/env python3
"""Show that a test guards a fix: it must fail with the fix undone and pass with the fix in place.

Usage:
  python revert_check.py UNDO.json --filter TEST [-p PACKAGE] [options] [-- TEST PROGRAM ARGUMENTS]
  python revert_check.py --restore [--project DIR]

UNDO.json has the form apply_edits.py takes, with file names relative to the project's folder. Here "old" is the fixed
text that stands in the file now, and "new" is the text without the fix.

The script undoes the fix, runs the test, puts every file back byte for byte, and runs the test again. It also checks
that cargo rebuilt the changed package, so an old build cannot pass for either answer. A copy of each file is kept until
it is back in place: if the script is cut off, --restore puts the files back.

Exit status 0 means the test failed without the fix and passed with it, 1 that it did not, 2 that no answer was
possible: the edits do not fit, the code without the fix does not compile, or no test matched.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import signal
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply_edits as edits  # noqa: E402
import cargo_runs as cargo  # noqa: E402


LONGEST_WAIT = 60  # seconds


def parser():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                allow_abbrev=False)
    p.add_argument("undo", nargs="?", metavar="UNDO.json", help="the edits that take the fix out")
    p.add_argument("--filter", metavar="TEXT", help="the test's name, or a part of it")
    p.add_argument("--restore", action="store_true", help="put back the files of a run that was cut off")
    cargo.add_options(p)
    return p


def saved_folder(target):
    return Path(target) / "revert-check" / "saved"


def save(folder, changes):
    """Keep a copy of every file before it changes. The folder also keeps a second run away."""
    try:
        folder.mkdir(parents=True)
    except FileExistsError:
        raise cargo.Refusal(f"{folder} exists: another revert check is running, or one was cut off. "
                            "If none is running, put its files back with --restore.") from None
    record = []
    for i, c in enumerate(changes):
        (folder / f"{i}.fixed").write_bytes(c.before)
        (folder / f"{i}.undone").write_bytes(c.after)
        record.append(str(c.path))
    (folder / "files.json").write_text(json.dumps(record), encoding="utf-8")


def restore(folder):
    """Put the saved files back and check them. A file that someone changed in the meantime is left alone."""
    record = folder / "files.json"
    if not record.is_file():
        if folder.is_dir():
            shutil.rmtree(folder)  # cut off before any file was changed
        return []
    kept = []
    for i, name in enumerate(json.loads(record.read_text(encoding="utf-8"))):
        path, fixed, undone = Path(name), (folder / f"{i}.fixed").read_bytes(), (folder / f"{i}.undone").read_bytes()
        now = path.read_bytes() if path.is_file() else None
        if now not in (fixed, undone):
            kept.append(f"{path} was changed during the check; its text before the check is in {folder / f'{i}.fixed'}")
            continue
        if now == undone:
            path.write_bytes(fixed)
        if path.read_bytes() != fixed:
            kept.append(f"{path} could not be put back; its text is in {folder / f'{i}.fixed'}")
    if not kept:
        late = make_newer([Path(n) for n in json.loads(record.read_text(encoding="utf-8"))], folder)
        shutil.rmtree(folder)
        if late:
            print(f"note: {late}; save the files again before the next build")
    return kept


def make_newer(paths, folder):
    """Cargo compiles a changed file only when it looks newer than the last build. Source files on a Windows drive under
    WSL, or on a network drive, get their time from another clock than the target folder; when that clock is behind,
    wait until it has caught up and save the file again. Returns what is wrong when the wait would be too long."""
    mark = folder / "clock"
    mark.write_bytes(b"")
    built = mark.stat().st_mtime_ns
    for path in paths:
        while (behind := (built - path.stat().st_mtime_ns) / 1e9) >= 0:
            if behind > LONGEST_WAIT:
                return f"the clock for {path} is {behind:.0f} s behind the one of the target folder"
            time.sleep(behind + 0.02)
            path.write_bytes(path.read_bytes())
    return None


def rebuilt(run, changes):
    """Whether cargo compiled a package that holds a changed file. Only Rust files must cause that."""
    sources = [c.path for c in changes if c.path.suffix == ".rs"]
    folders = [Path(m["manifest_path"]).resolve().parent for m in run.artifacts if not m.get("fresh")]
    return not sources or any(s.is_relative_to(f) for s in sources for f in folders)


def test(a, project, log, changes, program):
    """Run the chosen test once. Returns the run and its totals, or refuses when the run gives no answer."""
    run = cargo.run_cargo(cargo.test_command(a, a.filter, program), project, log, a.toolchain, a.timeout)
    tests = cargo.read_tests(run)
    detail = "\n\n".join([d["text"] for d in run.diagnostics if d["level"] == "error"][:3] or cargo.cargo_errors(run)[:3])
    if run.code is None:
        raise cargo.Refusal(f"the test did not end within {a.timeout:g} s; see {cargo.shown(log)}")
    if run.built is not True:
        raise cargo.Refusal(f"the code does not compile, so the test never ran:\n{cargo.clip(detail)}")
    if run.ok and not tests.passed and (a.filter or tests.programs):
        raise cargo.Refusal("the test is ignored; add -- --ignored" if tests.ignored else "no test matched")
    if not rebuilt(run, changes):
        raise cargo.Refusal("cargo used an old build instead of the changed file; is the file part of the tested package, "
                            "and is this computer's clock right?")
    return run, tests


def answer(run, tests):
    if run.ok:
        return f"passed ({tests.passed} test{'s' * (tests.passed != 1)})" if tests.programs else "passed"
    return f"failed ({', '.join(tests.failures) or 'the test program stopped without a result'})"


def check(argv):
    options, program = cargo.split(argv)
    a = parser().parse_args(options)
    project = a.project.resolve()
    if a.wsl:
        return cargo.run_in_wsl(__file__, a, argv, [a.undo])
    about = cargo.metadata(project, "--no-deps", toolchain=a.toolchain)
    target = cargo.target_folder(about)
    folder = saved_folder(target)
    if a.restore:
        there = folder.is_dir()
        left = restore(folder)
        print("\n".join(left) or ("the files are back as they were" if there else "there is nothing to put back"))
        return 2 if left else 0
    if not a.undo or not (a.filter or a.test):
        raise cargo.Refusal("name the edits file, and the test with --filter or --test")
    undo = edits.read_edits(Path(a.undo).read_bytes().decode("utf-8-sig"))
    changes, problems = edits.plan(undo, project)
    if problems:
        raise cargo.Refusal("the edits do not fit, so nothing was changed:\n" + "\n".join(problems))
    if not changes:
        raise cargo.Refusal("the edits together change nothing")
    logs = target / "revert-check" / time.strftime("%Y%m%d-%H%M%S")
    save(folder, changes)
    try:
        edits.write(changes)
        late = make_newer([c.path for c in changes], folder)
        if late:
            raise cargo.Refusal(late)
        without, broken = test(a, project, logs / "without-the-fix.log", changes, program)
    finally:
        left = restore(folder)
        names = ", ".join(c.path.relative_to(project).as_posix() for c in changes)
        print("\n".join(left) or f"put back: {names}", flush=True)
    if left:
        return 2
    print(f"without the fix: {answer(without, broken)}")
    for name, text in list(broken.failures.items())[:3]:
        print(cargo.clip(text, 12))
    fixed, whole = test(a, project, logs / "with-the-fix.log", changes, program)
    print(f"with the fix:    {answer(fixed, whole)}")
    print(f"logs: {cargo.shown(logs)}")
    proved = not without.ok and fixed.ok
    print("RESULT: " + ("the test guards the fix" if proved else "the test does NOT guard the fix"))
    return 0 if proved else 1


def end(*_):
    sys.exit(2)  # lets the finally block put the files back


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for name in ("SIGTERM", "SIGHUP", "SIGBREAK"):
        if hasattr(signal, name):
            signal.signal(getattr(signal, name), end)
    try:
        return check(sys.argv[1:])
    except (cargo.Refusal, edits.Refusal, OSError, UnicodeDecodeError) as error:
        print(f"revert_check has no answer: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
