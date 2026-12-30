#!/usr/bin/env python3
"""Run a project's checks with cargo and print one short result, taken from cargo's own exit codes.

Usage:
  python rust_check.py [STEP]... [options] [-- TEST PROGRAM ARGUMENTS]
  python rust_check.py                              fmt, clippy and test on the whole workspace
  python rust_check.py test --filter parse -p core  the tests of one package whose name contains "parse"
  python rust_check.py test --filter sync --repeat 20
  python rust_check.py --set window                 the arguments the project saved under that name

Steps: fmt (checks the format and changes nothing), check, clippy, build, test, doc.

Every step runs even when an earlier one failed, and passes only when cargo itself ended with 0. The whole output goes
to a log; the screen gets one line for each step, the errors, warnings and failed tests, and the result in the last
line. A run in which the filters leave no test is a failure.

A project keeps its own arguments in Cargo.toml, under [workspace.metadata.rust-check] or [package.metadata.rust-check]:
"always" is added to every run, "default" is used when no step and no set is named, and any other name is a set. When no
step comes out of all this, the steps are fmt, clippy and test.

Exit status 0 means every step passed, 1 that a step failed, 2 that there is no result: the checks could not run, or a
revert check (revert_check.py) took a fix out of the code at the same time.
"""
from __future__ import annotations

import argparse
import contextlib
import os
import shutil
import sys
import threading
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the skill's folder
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cargo_runs as cargo  # noqa: E402
import project_hold as holds  # noqa: E402

STEPS = ("fmt", "check", "clippy", "build", "test", "doc")
DEFAULT = ["fmt", "clippy", "test"]
KEPT_LOGS = 20
WITH_VALUE = ("--test-threads", "--skip", "--logfile", "--color", "--format", "--shuffle-seed", "-Z")  # of the test programs
PACKAGES_AT_ONCE = 40  # cargo fmt hands every file name to rustfmt in one command, which Windows limits in length


def parser():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                allow_abbrev=False)
    p.add_argument("steps", nargs="*", metavar="STEP", help=", ".join(STEPS))
    p.add_argument("--set", metavar="NAME", help="use the arguments saved under this name in Cargo.toml")
    p.add_argument("--filter", metavar="TEXT", help="run only tests whose name contains this")
    p.add_argument("--repeat", type=int, default=1, metavar="N",
                   help="run the test step N times, to find a test that fails now and then")
    p.add_argument("--deny-warnings", action="store_true", help="a step with a warning fails")
    p.add_argument("--fail-fast", action="store_true", help="stop after the first step that fails")
    p.add_argument("--show", type=int, default=10, metavar="N", help="messages to print for each step; default 10")
    p.add_argument("--log-dir", type=Path, metavar="DIR", help="where the logs go; default: rust-check in the target folder")
    cargo.add_options(p)
    return p


def arguments(argv, saved):
    """The parsed command line, with the project's saved arguments in front of it."""
    argv, program = cargo.split(argv)
    a = parser().parse_intermixed_args(argv)
    chosen = [listed(saved, "always")]
    if a.set:
        if a.set not in saved or a.set == "always":
            names = ", ".join(sorted(set(saved) - {"always"})) or "none"
            raise cargo.Refusal(f"Cargo.toml saves no set named {a.set}; it has: {names}")
        chosen.append(listed(saved, a.set))
    elif not a.steps:
        chosen.append(listed(saved, "default"))
    parts = [cargo.split(part) for part in chosen]  # each list can have a -- of its own
    first, first_program = ([x for part in parts for x in part[i]] for i in (0, 1))
    if any(x.split("=")[0] in ("--set", "--project", "--wsl", "--wsl-user") for x in first):
        raise cargo.Refusal("the arguments saved in Cargo.toml cannot hold --set, --project or --wsl")
    a = parser().parse_intermixed_args([*first, *argv])
    unknown = [s for s in a.steps if s not in STEPS]
    if unknown:
        raise cargo.Refusal(f"unknown step {unknown[0]}; the steps are {', '.join(STEPS)}")
    if a.repeat < 1:
        raise cargo.Refusal("--repeat needs a number of at least 1")
    a.steps = list(dict.fromkeys(a.steps or DEFAULT))
    a.program = [*first_program, *program]
    return a


def listed(saved, name):
    value = saved.get(name, [])
    if not isinstance(value, list) or not all(isinstance(x, str) for x in value):
        raise cargo.Refusal(f"rust-check.{name} in Cargo.toml must be a list of strings")
    return value


def saved_arguments(about):
    """The rust-check table of the workspace, or of its only package."""
    tables = [about.get("metadata"), *(p.get("metadata") for p in about["packages"] if len(about["packages"]) == 1)]
    for table in tables:
        if isinstance(table, dict) and isinstance(table.get("rust-check"), dict):
            return table["rust-check"]
    return {}


def fmt_step(a, project, about, log):
    """cargo fmt on the workspace's own packages. Its --all would also format path dependencies outside the workspace."""
    names = a.package or [p["name"] for p in about["packages"]]
    runs, files = [], []
    for i in range(0, len(names), PACKAGES_AT_ONCE):
        part = log.with_name(f"{log.stem}-{i // PACKAGES_AT_ONCE + 1}.log") if len(names) > PACKAGES_AT_ONCE else log
        packages = [x for n in names[i:i + PACKAGES_AT_ONCE] for x in ("-p", n)]
        runs.append(cargo.run_cargo(["fmt", "--check", *packages], project, part, a.toolchain, a.timeout))
        files += [os.path.relpath(name, project) if os.path.isabs(name) else name for name in runs[-1].unformatted]
    files = list(dict.fromkeys(files))
    bad = [r for r in runs if not r.ok]
    text = f"{len(files)} file{'s' * (len(files) != 1)} to format: {', '.join(files[:a.show])}" if files else ""
    return not bad, sum(r.seconds for r in runs), text, [e for r in bad for e in r.errors], stopped(bad)


def stopped(runs):
    return any(r.code is None for r in runs)


def build_step(step, a, project, log):
    extra = {"check": ["--all-targets"], "clippy": ["--all-targets"], "build": [], "doc": ["--no-deps"]}[step]
    command = [step, *extra, "--message-format=json", *cargo.cargo_options(a)]
    run = cargo.run_cargo(command, project, log, a.toolchain, a.timeout)
    notes = counts(run)
    if step == "build" and run.ok:
        for made in run.artifacts:
            if made.get("executable") and "bin" in made["target"]["kind"]:
                size = os.path.getsize(made["executable"]) / 1e6
                notes.append(f"{cargo.shown(made['executable'])} ({size:.1f} MB)")
    return run, notes


def counts(run):
    return [f"{n} {level}{'s' * (n != 1)}" for level in ("error", "warning") if (n := run.count(level))]


def test_step(a, project, log):
    """The test step, once or --repeat times. Returns the runs, their totals and how often each test failed."""
    command = cargo.test_command(a, a.filter, a.program)
    runs, totals, failures = [], cargo.Tests(), {}
    for i in range(a.repeat):
        part = log if a.repeat == 1 else log.with_name(f"{log.stem}-{i + 1}.log")
        run = cargo.run_cargo(command, project, part, a.toolchain, a.timeout)
        tests = run.tests
        runs.append(run)
        for key, text in tests.failures.items():
            times, first = failures.get(key, (0, text))
            failures[key] = (times + 1, first)
        if i == 0 or tests.failed:
            totals = tests
        if not run.built:
            break
    return runs, totals, failures


def names_among(program):
    """The test names among the arguments for the test programs, which are neither an option nor the value of one."""
    names, rest = [], iter(program)
    for x in rest:
        if x in WITH_VALUE:
            next(rest, None)
        elif not x.startswith("-"):
            names.append(x)
    return names


def report_tests(a, runs, totals, failures):
    silent = totals.started > totals.programs  # a program without totals may have run what was asked for
    named = totals.programs and (a.lib or a.test or names_among(a.program))
    chosen = a.filter or not silent and (totals.filtered or named)
    empty = all(r.ok for r in runs) and chosen and not totals.passed + totals.failed
    notes = counts(runs[0])
    if runs[0].built and a.repeat == 1:
        notes.append(f"{totals.passed} passed, {totals.failed} failed, {totals.ignored} ignored" if totals.programs
                     else "the test programs gave no totals")
    if empty:
        notes = ["the matching tests are ignored; add -- --ignored to run them" if totals.ignored else "no test matched"]
    if a.repeat > 1:
        notes.append(f"{sum(not r.ok for r in runs)} of {len(runs)} runs failed")
    messages, names = [], [name for _, name in failures]
    for (program, name), (times, text) in failures.items():
        where = f" in {program}" if names.count(name) > 1 else ""
        often = f" (failed in {times} of {len(runs)} runs)" if a.repeat > 1 else ""
        messages.append(f"test {name}{where}{often}\n{text}")
    return all(r.ok for r in runs) and not empty, notes, messages


def run_step(step, a, project, about, log, printed):
    """Run one step and print its line. Returns whether it passed, and the messages to show below."""
    if step == "fmt":
        good, seconds, text, errors, late = fmt_step(a, project, about, log)
        notes, messages, runs = [text] if text else [], errors, []
    else:
        if step == "test":
            runs, totals, failures = test_step(a, project, log)
            good, notes, messages = report_tests(a, runs, totals, failures)
        else:
            run, notes = build_step(step, a, project, log)
            runs, good, messages = [run], run.ok, []
        seconds, late = sum(r.seconds for r in runs), stopped(runs)
        found = sorted(runs[0].diagnostics, key=lambda d: d["level"])
        messages = [cargo.clip(d["text"]) for d in found if d["text"] not in printed] + messages
        printed.update(d["text"] for d in found)
        messages += [cargo.clip(e) for e in dict.fromkeys(e for r in runs if not r.ok for e in r.errors)]
        if a.deny_warnings and runs[0].count("warning"):
            good = False
            notes.append("warnings are denied")
        if any(r.waited for r in runs):
            notes.append("waited for another cargo run")
    if late:
        notes.append(f"stopped after {a.timeout:g} s")
        messages += ["\n".join(["the last output before the stop:", *cargo.last_lines(r.last)])
                     for r in runs if r.code is None]
    print(f"{step:7} {'passed' if good else 'FAILED'} {seconds:7.1f} s  {'; '.join(notes)}".rstrip(), flush=True)
    return good, messages


def clear_logs(base):
    """Keep the logs of the last runs, and those of a run that has not ended."""
    for old in sorted(d for d in base.iterdir() if d.is_dir())[:-KEPT_LOGS]:
        with contextlib.suppress(OSError):
            if not holds.is_running(old):
                shutil.rmtree(old, ignore_errors=True)


class Watch(threading.Thread):
    """Looks out for a revert check of the project while the steps run. It takes a fix out for a while, so a result from that
    time would be about other code. Looking leaves nothing in the project, and any number of rounds can run side by side."""

    def __init__(self, folders):
        super().__init__(daemon=True)
        self.folders, self.seen, self.over = folders, None, threading.Event()

    def look(self):
        """The folder whose fix is out of the code, or was since the start. None when there is no such folder."""
        if found := next((f for f in self.folders if holds.without_fix(f)), None):
            self.seen = found  # and never None again: the thread and the steps look at the same time
        return self.seen

    def run(self):
        while not self.look() and not self.over.wait(0.2):  # a revert check shows for longer that a fix is out
            pass


def refuse(folder):
    raise cargo.Refusal(f"a revert check of {folder} is running or was cut off, so a fix can be missing from the code. Wait until "
                        f"it has ended. When none is running, revert_check.py --restore --project {folder} puts the files back")


def check(argv):
    early = parser().parse_intermixed_args(cargo.split(argv)[0])
    project = early.project.resolve()
    if not project.is_dir():
        raise cargo.Refusal(f"{project} is not a folder")
    if early.wsl:
        return cargo.run_in_wsl(__file__, early, argv, parser())
    try:
        about = cargo.metadata(project, "--no-deps", toolchain=early.toolchain)
    except cargo.Refusal:
        folder = holds.find(project)
        if folder and holds.without_fix(folder):  # the code without the fix can have a broken Cargo.toml
            refuse(folder)
        raise
    watch = Watch(holds.folders(about))
    if folder := watch.look():
        refuse(folder)
    if not about["packages"]:
        raise cargo.Refusal("the workspace has no packages")
    a = arguments(argv, saved_arguments(about))
    base = (a.log_dir or cargo.target_folder(about) / "rust-check").resolve()
    with holds.log_folder(base) as logs:
        if not a.log_dir:
            clear_logs(base)
        return run_steps(a, project, about, watch, logs)


def run_steps(a, project, about, watch, logs):
    count = len(a.package or about["packages"])
    print(f"checking {cargo.shown(project)}, {count} package{'s' * (count != 1)}", flush=True)
    failed, below, printed = [], [], set()
    watch.start()
    for number, step in enumerate(a.steps, 1):
        good, messages = run_step(step, a, project, about, logs / f"{number}-{step}.log", printed)
        if folder := watch.look():
            print(f"\nlogs: {cargo.shown(logs)}\nRESULT: none, because a revert check of {folder} took a fix out of the code while the "
                  "steps ran; wait until it has ended and run them again")
            return 2
        if messages:
            left = len(messages) - a.show
            shown = messages[:a.show] + ([f"... {left} more in the log"] if left > 0 else [])
            below.append(f"\n== {step}\n" + "\n\n".join(shown))
        if not good:
            failed.append(step)
            if a.fail_fast:
                break
    watch.over.set()
    for text in below:
        print(text)
    print(f"\nlogs: {cargo.shown(logs)}")
    print(f"RESULT: {'FAILED (' + ', '.join(failed) + ')' if failed else 'passed (' + ', '.join(a.steps) + ')'}")
    return 1 if failed else 0


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        return check(sys.argv[1:])
    except (cargo.Refusal, OSError, RuntimeError) as error:
        print(f"rust_check cannot run: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
