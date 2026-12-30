#!/usr/bin/env python3
"""Show that a test guards a fix: it must fail with the fix undone and pass with the fix in place.

Usage:
  python revert_check.py UNDO.json --filter TEST [-p PACKAGE] [options] [-- TEST PROGRAM ARGUMENTS]
  python revert_check.py --restore [--project DIR]

UNDO.json has the form apply_edits.py takes, with file names relative to the project's folder. Here "old" is the fixed
text that stands in the file now, and "new" is the text without the fix.

The script undoes the fix, runs the test, puts every file back byte for byte, and runs the test again. It also checks
that cargo rebuilt the changed package, so an old build cannot pass for either answer. Copies of the files stay in the
folder .revert-check of the workspace until the files are back in place: if the script is cut off, --restore puts them back.

Exit status 0 means the test failed without the fix and passed with it, 1 that it did not, 2 that no answer was
possible: the edits do not fit, the code without the fix does not compile, or no test matched.
"""
from __future__ import annotations

import argparse
import contextlib
import os
import signal
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the skill's folder
sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply_edits as edits  # noqa: E402
import cargo_runs as cargo  # noqa: E402
import project_hold as holds  # noqa: E402

LONGEST_WAIT = 60  # seconds


def parser():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                allow_abbrev=False)
    p.add_argument("undo", nargs="?", metavar="UNDO.json", help="the edits that take the fix out")
    p.add_argument("--filter", metavar="TEXT", help="the test's name, or a part of it")
    p.add_argument("--restore", action="store_true", help="put back the files of a run that was cut off")
    cargo.add_options(p)
    return p


def make_newer(paths, folder):
    """Cargo compiles a changed file only when it looks newer than the last build. Source files on a Windows drive under
    WSL, or on a network drive, get their time from another clock than the target folder; when that clock is behind,
    wait until it has caught up and save the file again. Returns what is wrong when that is not possible. An error means that
    a file is not in its place."""
    try:
        handle, mark = tempfile.mkstemp(dir=folder, prefix="clock-")
        os.close(handle)
        built = os.stat(mark).st_mtime_ns
        os.unlink(mark)
        for path in paths:
            while (behind := (built - path.stat().st_mtime_ns) / 1e9) >= 0:
                if behind > LONGEST_WAIT:
                    return f"the clock for {path} is {behind:.0f} s behind the one of the target folder"
                time.sleep(behind + 0.02)
                data = path.read_bytes()
                edits.write([edits.Change(path, data, data.decode("utf-8", "surrogateescape"))])
    except edits.Unfinished:
        raise
    except OSError as error:
        return f"the files could not be made newer than the last build ({error})"
    return None


def not_rebuilt(run, changes):
    """The changed files whose package cargo did not compile. Only Rust files must cause that. A file belongs to the package
    of the nearest Cargo.toml above it."""
    compiled = {Path(m["manifest_path"]).resolve().parent for m in run.artifacts if not m.get("fresh")}
    return [c.path for c in changes if c.path.suffix == ".rs"
            and next((f for f in c.path.parents if (f / "Cargo.toml").is_file()), None) not in compiled]


def test(a, project, log, changes, program):
    """Run the chosen test once. Returns the run and its totals, or refuses when the run gives no answer."""
    run = cargo.run_cargo(cargo.test_command(a, a.filter, program), project, log, a.toolchain, a.timeout)
    tests = run.tests
    detail = "\n\n".join([d["text"] for d in run.diagnostics if d["level"] == "error"][:3] or run.errors[:3])
    if run.code is None:
        raise cargo.Refusal(f"the test did not end within {a.timeout:g} s; see {cargo.shown(log)}")
    if run.built is not True:
        raise cargo.Refusal(f"the code does not compile, so the test never ran:\n{cargo.clip(detail)}")
    if run.unstarted:
        raise cargo.Refusal(f"a test program could not be started, so its tests never ran:\n{cargo.clip(detail or run.unstarted[0])}")
    if run.uncompiled:
        raise cargo.Refusal(f"a doctest does not compile, so it never ran:\n{cargo.clip(run.uncompiled[0])}")
    if run.ok and not tests.passed and (a.filter or tests.programs):
        raise cargo.Refusal("the test is ignored; add -- --ignored" if tests.ignored else "no test matched")
    if old := not_rebuilt(run, changes):
        raise cargo.Refusal(f"cargo used an old build instead of the changed file {old[0]}; is the file part of the tested "
                            "package, and is this computer's clock right?")
    return run, tests


def answer(run, tests):
    if run.ok:
        return f"passed ({tests.passed} test{'s' * (tests.passed != 1)})" if tests.programs else "passed"
    names = dict.fromkeys(name for _, name in tests.failures)
    return f"failed ({', '.join(names) or 'the test program stopped without a result'})"


def put_back(hold, clock):
    """Put the files back, say so, and return whether all is as it was."""
    late = []
    good, problems = hold.put_back(lambda files: late.append(make_newer(files, clock)))
    names = ", ".join(path.relative_to(hold.root).as_posix() for path in good)
    for text in [*([f"put back: {names}"] if good else []), *problems]:
        print(text, flush=True)
    if late[0]:
        print(f"note: {late[0]}; save the files again before the next build")
    return not problems


def restore(project):
    """The command --restore. It needs no cargo, because the code without the fix can have a broken Cargo.toml."""
    root = holds.find(project)
    hold = holds.Hold(root) if root else None
    try:
        if not hold or not hold.record["files"]:
            print("there is nothing to put back")
            return 0
        started = hold.project.resolve()
        if project not in (root, started):
            raise cargo.Refusal(f"the check that was cut off was started for {started}; add --project {started}")
        return 0 if put_back(hold, tempfile.gettempdir()) else 2
    finally:
        if hold:
            hold.release()


def check(argv):
    options, program = cargo.split(argv)
    a = parser().parse_intermixed_args(options)
    project = a.project.resolve()
    if a.wsl:
        return cargo.run_in_wsl(__file__, a, argv, parser(), files=True)
    if a.restore:
        return restore(project)
    if not a.undo or not (a.filter or a.test):
        raise cargo.Refusal("name the edits file, and the test with --filter or --test")
    try:
        about = cargo.metadata(project, "--no-deps", toolchain=a.toolchain)
    except cargo.Refusal as error:
        hint = "\nAn earlier check may have been cut off here; --restore puts its files back." if holds.find(project) else ""
        raise cargo.Refusal(f"{error}{hint}") from None
    own, taken = holds.held_by(about, project), {}
    with contextlib.ExitStack() as at_the_end:
        for folder in holds.folders(about):
            hold = taken[folder] = holds.Hold(folder, project if folder == own else None)
            at_the_end.callback(hold.release)
            if hold.record["files"]:
                raise cargo.Refusal("an earlier check was cut off; put its files back first, with --restore --project "
                                    f"{hold.project.resolve()}")
        return compare(a, project, program, about, taken[own])


def compare(a, project, program, about, hold):
    """Test without the fix and with it. The project is held all the time, so no other check changes a file in between."""
    undo = edits.read_edits(Path(a.undo).read_bytes().decode("utf-8-sig"))
    changes, problems = edits.plan(undo, project)
    if problems:
        raise cargo.Refusal("the edits do not fit, so nothing was changed:\n" + "\n".join(problems))
    if not changes:
        raise cargo.Refusal("the edits together change nothing")
    with holds.log_folder(cargo.target_folder(about) / "revert-check") as logs:
        return compare_runs(a, project, program, hold, changes, logs)


def compare_runs(a, project, program, hold, changes, logs):
    try:
        hold.save(changes)
        edits.write(changes)
        late = make_newer([c.path for c in changes], logs)
        if late:
            raise cargo.Refusal(late)
        without, broken = test(a, project, logs / "without-the-fix.log", changes, program)
    finally:
        whole = put_back(hold, logs)
    if not whole:
        return 2
    print(f"without the fix: {answer(without, broken)}")
    for text in [t for t in map(str, broken.failures.values()) if t][:3]:
        print(cargo.clip(text, 12))
    fixed, passed = test(a, project, logs / "with-the-fix.log", changes, program)
    print(f"with the fix:    {answer(fixed, passed)}")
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
    except (cargo.Refusal, edits.Refusal, holds.Busy, OSError, UnicodeDecodeError, RuntimeError) as error:
        print(f"revert_check has no answer: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
