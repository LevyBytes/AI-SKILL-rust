"""Run cargo, keep its whole output in a log, and read the result from cargo's exit code and JSON messages.

Shared by rust_check.py, revert_check.py and crate_source.py; it has no command line of its own.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import time
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path

HIDDEN = getattr(subprocess, "CREATE_NO_WINDOW", 0)
IN_WSL = "RUST_SCRIPTS_IN_WSL"  # set by the Windows side when it starts a script again inside WSL
QUIET = {"CARGO_TERM_COLOR": "never", "CARGO_TERM_PROGRESS_WHEN": "never", "CARGO_TERM_QUIET": "false"}
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
SUMMARY = re.compile(r"aborting due to|\d+ warnings? emitted")
RESULT = re.compile(r"test result: \w+\. (\d+) passed; (\d+) failed; (\d+) ignored; \d+ measured; (\d+) filtered out")
FAILURE = re.compile(r"---- (.+) stdout ----$")
PROGRAM = re.compile(r"\s+(?:Running (.+)|(Doc-tests .+))$")
UNSTARTED = re.compile(r"\s+could not execute process `")  # cargo's words when the system could not start a program at all
UNSTARTED_DOCTEST = "Couldn't run the test:"  # and rustdoc's
UNCOMPILED_DOCTEST = "Couldn't compile the test."  # rustdoc's words too, right after the last line of the compiler
COMPILER_END = re.compile(r"error: aborting due to |For more information about (?:this|an) error, try `rustc --explain ")
KNOWN = re.compile(r"error: (?:could not compile|(?:doc)?test failed|\d+ targets? failed|test run failed)")
DIFFERENCE = re.compile(r"Diff in (?:\\\\\?\\)?(.+?)(?::\d+| at line \d+):$")
HEADING = re.compile(r"\s+(?:Running|Doc-tests|Compiling|Checking|Documenting|Finished|Blocking) ")
OWN_SUMMARY = re.compile(r"warning: (?:`[^`]+` \([^)]*\) generated \d|build failed, waiting)")
DETAIL = re.compile(r"\s*(?:-->|:::|\||=|\d+ +\|)")  # the lines that belong to a warning of cargo's own
MAX_LINES = 40
MAX_ERRORS = 50
LONGEST = 16_000_000  # bytes of a line that are read at once
WIDEST = 2000  # characters of a line that are kept outside the log

# Runs in bash inside WSL. Each argument says what it is, "p:" a Windows path to translate or "t:" any other text.
WSL_START = ('args=(); for a in "$@"; do case "$a" in p:*) a=$(wslpath -u "${a#p:}") || exit 2 ;; *) a="${a#t:}" ;; esac; '
             'args+=("$a"); done; '
             'export RUST_SCRIPTS_IN_WSL=1 PATH="$PATH:$HOME/.cargo/bin"; exec python3 -B "${args[@]}" 2>&1')


class Refusal(ValueError):
    """The request cannot be carried out; the message says why."""


class Excerpt:
    """The first and the last lines of a text that can be very long. A failed test says why at its end."""

    def __init__(self, limit=MAX_LINES):
        self.first, self.room, self.last, self.count = [], limit // 3, deque(maxlen=limit - limit // 3), 0

    def add(self, line):
        self.count += 1
        if len(self.first) < self.room:
            self.first.append(line)
        else:
            self.last.append(line)

    def __str__(self):
        left_out = self.count - len(self.first) - len(self.last)
        middle = [f"... {left_out} lines left out; the log has them"] if left_out else []
        return "\n".join([*self.first, *middle, *self.last]).strip("\n")


@dataclass
class Tests:
    """What the test programs of one run reported."""
    passed: int = 0
    failed: int = 0
    ignored: int = 0
    filtered: int = 0
    failures: dict[tuple[str, str], Excerpt] = field(default_factory=dict)  # program and test name: what the test printed
    started: int = 0  # how many test programs cargo named
    programs: int = 0  # how many of them reported totals; one with a main function of its own may not


@dataclass
class Run:
    """One finished cargo command, without the output, which can be very long and stands in the log."""
    code: int | None  # None when the time limit stopped it
    seconds: float
    diagnostics: list[dict] = field(default_factory=list)  # level and text, each distinct message once
    artifacts: list[dict] = field(default_factory=list)
    built: bool | None = None  # cargo's own word on the build; None when it never said
    errors: list[str] = field(default_factory=list)  # errors that cargo words itself
    tests: Tests = field(default_factory=Tests)
    unstarted: list[str] = field(default_factory=list)  # why a test program, or the runner for it, could not be started
    uncompiled: list[str] = field(default_factory=list)  # what the compiler said about each doctest that does not compile
    unformatted: dict[str, None] = field(default_factory=dict)  # files that cargo fmt would change
    waited: bool = False  # for another cargo command
    last: deque[str] = field(default_factory=lambda: deque(maxlen=60))  # the last lines of the output

    @property
    def ok(self):
        return self.code == 0

    def count(self, level):
        return sum(d["level"] == level for d in self.diagnostics)


def cargo_program(toolchain=None):
    program = shutil.which("cargo")
    if not program:
        raise Refusal("cargo was not found on PATH")
    return [program, *([f"+{toolchain}"] if toolchain else [])]


def environment(project):
    env = {**os.environ, **QUIET}
    if env.get(IN_WSL) and not env.get("CARGO_TARGET_DIR"):
        # Windows and Linux builds in one folder would undo each other.
        cache = Path(env.get("XDG_CACHE_HOME") or Path.home() / ".cache")
        mark = hashlib.sha256(os.fsencode(project)).hexdigest()[:8]
        env["CARGO_TARGET_DIR"] = str(cache / "rust-scripts" / f"{project.name}-{mark}")
    return env


def metadata(project, *options, toolchain=None):
    """cargo metadata as a dictionary. With --no-deps or --frozen it writes nothing: cargo's notes about the compiler, which
    would go into the target folder, are switched off."""
    command = [*cargo_program(toolchain), "metadata", "--format-version", "1", *options]
    done = subprocess.run(command, cwd=project, env={**environment(project), "CARGO_CACHE_RUSTC_INFO": "0"}, stdin=subprocess.DEVNULL,
                          capture_output=True, creationflags=HIDDEN)
    if done.returncode:
        raise Refusal(done.stderr.decode("utf-8", "replace").strip() or f"cargo metadata ended with {done.returncode}")
    return json.loads(done.stdout)


def target_folder(about):
    """The project's target folder. A new one gets the mark that cargo gives a folder it makes itself, which tells backup
    programs to leave it out."""
    folder = Path(about["target_directory"])
    if not folder.exists():
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "CACHEDIR.TAG").write_bytes(b"Signature: 8a477f597d28d172789f06886806bc55\n"
                                              b"# This folder holds build results. See https://bford.info/cachedir/\n")
    return folder


def host(project, toolchain=None):
    """The target triple of this computer, as cargo names it."""
    done = subprocess.run([*cargo_program(toolchain), "-vV"], cwd=project, stdin=subprocess.DEVNULL, capture_output=True,
                          creationflags=HIDDEN)
    found = re.search(rb"^host: (\S+)", done.stdout, re.M)
    if not found:
        raise Refusal("cargo did not name this computer's target")
    return found[1].decode()


def stop(process):
    """End a process and everything it started."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"], capture_output=True, creationflags=HIDDEN)
    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    process.wait()


def run_cargo(arguments, project, log, toolchain=None, timeout=None):
    """Run one cargo command in the project's folder. The output goes to a file, not a pipe: a program that a test
    leaves running can hold a pipe open, and cargo's end would never be seen. Then the output is read line by line, because
    it can be larger than the memory."""
    log.parent.mkdir(parents=True, exist_ok=True)
    raw = log.with_suffix(".raw")
    command = [*cargo_program(toolchain), *arguments]
    began = time.monotonic()
    with open(raw, "wb") as out:
        process = subprocess.Popen(command, cwd=project, env=environment(project), stdin=subprocess.DEVNULL, stdout=out,
                                   stderr=subprocess.STDOUT, creationflags=HIDDEN, start_new_session=os.name != "nt")
        try:
            code = process.wait(timeout)
        except subprocess.TimeoutExpired:
            stop(process)
            code = None
        except BaseException:
            stop(process)
            raise
    run = Run(code, time.monotonic() - began)
    reader = Reader(run)
    with open(raw, "rb") as output, open(log, "w", encoding="utf-8", errors="replace") as out:
        out.write(f"$ cargo {' '.join(arguments)}\n(in {project})\n\n")
        left = os.fstat(output.fileno()).st_size  # a program left running can go on writing
        while left > 0 and (line := output.readline(min(left, LONGEST))):
            left -= len(line)
            text = reader.read(line.decode("utf-8", "replace"))
            if text is not None:
                out.write(text + "\n")
        end = "stopped at the time limit" if code is None else f"exit code {code}"
        out.write(f"\n{end} after {run.seconds:.1f} s\n")
    reader.finish()
    try:
        raw.unlink()
    except OSError:
        pass  # a program left running can still hold it on Windows
    return run


class Reader:
    """Reads the output of a cargo command line by line and keeps in the run what a report needs."""

    def __init__(self, run):
        self.run, self.building, self.seen = run, True, set()
        self.warnings, self.warning = [], None  # cargo's own warnings, and the one whose lines come now
        self.errors, self.error = deque(maxlen=MAX_ERRORS), None
        self.program, self.failure, self.listing = "", None, False
        self.passing = False  # in the part that --show-output adds for tests that passed

    def read(self, line):
        """Take in one line and return it as the log shows it: a JSON message in the compiler's own words, or not at all."""
        line = ANSI.sub("", line.rstrip("\r\n"))
        if self.building and line.startswith('{"reason":'):
            try:
                message = json.loads(line)
            except ValueError:
                message = {}
            if message.get("reason"):
                return self.read_message(message)
        kept = line[:WIDEST]
        if self.building:
            self.read_warning(kept)
            if found := DIFFERENCE.match(kept):
                self.run.unformatted[found[1]] = None
        if not self.failure:
            self.read_error(kept)
        self.read_tests(kept)
        self.run.waited |= kept.lstrip().startswith("Blocking waiting for file lock")
        self.run.last.append(kept)
        return line

    def read_message(self, message):
        kind = message["reason"]
        if kind == "compiler-message":
            self.add_diagnostic(message["message"])
            return (message["message"].get("rendered") or message["message"]["message"]).rstrip()
        if kind == "compiler-artifact":
            self.run.artifacts.append(message)
        elif kind == "build-finished":
            self.run.built = message["success"]
            self.building = False
        return None

    def add_diagnostic(self, message):
        text = (message.get("rendered") or message["message"]).strip()
        level = "error" if message["level"].startswith("error") else message["level"]
        if level in ("error", "warning") and not SUMMARY.match(message["message"]) and text not in self.seen:
            self.seen.add(text)
            self.run.diagnostics.append({"level": level, "text": text})

    def read_warning(self, line):
        """A warning that cargo words itself, such as an unused key in Cargo.toml."""
        if line.startswith("warning: ") and not OWN_SUMMARY.match(line):
            self.warning = [line]
            self.warnings.append(self.warning)
        elif self.warning and DETAIL.match(line):
            self.warning.append(line)
        else:
            self.warning = None

    def read_error(self, line):
        """An error that cargo words itself, such as a bad manifest, a failed build script or a crashed test program."""
        if line.startswith("error"):
            self.error = {"known": bool(KNOWN.match(line)), "text": Excerpt(), "before": list(self.run.last), "caused": False}
            self.errors.append(self.error)
        elif line.startswith(("warning", "test ", "running ", "note: test exited")) or HEADING.match(line):
            self.error = None
        if self.error:
            self.error["text"].add(line)
            if self.error["caused"] and not self.building and UNSTARTED.match(line):
                self.run.unstarted.append(line.strip())
            self.error["caused"] |= line == "Caused by:"

    def read_tests(self, line):
        tests = self.run.tests
        if self.program.startswith("Doc-tests ") and line.startswith(UNCOMPILED_DOCTEST):
            before = [x for x in self.run.last if x.strip()]
            if before and COMPILER_END.match(before[-1]):  # else a doctest printed it
                self.run.uncompiled.append(str(self.failure or "\n".join(before[-12:])))  # with --nocapture it stands outside the failures
        if result := RESULT.match(line):
            tests.passed += int(result[1])
            tests.failed += int(result[2])
            tests.ignored += int(result[3])
            tests.filtered += int(result[4])
            tests.programs += 1
            self.failure, self.listing, self.passing = None, False, False
        elif line in ("successes:", "failures:"):
            self.failure, self.passing = None, line == "successes:"
            self.listing = not self.passing
        elif self.passing:
            pass
        elif block := FAILURE.match(line):
            self.failure, self.listing = Excerpt(), False
            tests.failures[self.program, block[1]] = self.failure
        elif self.failure:
            if self.program.startswith("Doc-tests ") and not self.failure.count and line.startswith(UNSTARTED_DOCTEST):
                self.run.unstarted.append(line)
            self.failure.add(line)
        elif program := PROGRAM.match(line):
            self.program, self.listing = program[1] or program[2], False
            tests.started += 1
        elif self.listing and re.match(r"    \S", line):
            tests.failures.setdefault((self.program, line.strip()), Excerpt())

    def finish(self):
        for lines in self.warnings:
            self.add_diagnostic({"level": "warning", "message": lines[0], "rendered": "\n".join(lines)})
        for error in self.errors:
            if error["caused"]:  # a crash says why just before cargo's own message
                self.run.errors.append("\n".join([*last_lines(error["before"]), str(error["text"])]))
            elif not error["known"]:
                self.run.errors.append(str(error["text"]))


def last_lines(lines, count=6):
    return [x for x in lines if x.strip() and not HEADING.match(x)][-count:]


def clip(text, limit=MAX_LINES):
    short = Excerpt(limit)
    for line in str(text).strip("\n").split("\n"):
        short.add(line)
    return str(short)


def add_options(parser):
    """The cargo options that rust_check.py and revert_check.py share."""
    parser.add_argument("--project", type=Path, default=Path("."), metavar="DIR",
                        help="the project's folder; default: this one")
    parser.add_argument("-p", "--package", action="append", default=[], metavar="NAME", help="only this package; repeatable")
    parser.add_argument("--features", action="append", default=[], metavar="LIST",
                        help="features to switch on, as cargo takes them")
    parser.add_argument("--all-features", action="store_true")
    parser.add_argument("--no-default-features", action="store_true")
    parser.add_argument("--target", metavar="TRIPLE", help="build for this target")
    parser.add_argument("--release", action="store_true")
    parser.add_argument("--locked", action="store_true", help="fail instead of changing Cargo.lock")
    parser.add_argument("--offline", action="store_true", help="use only what is already downloaded")
    parser.add_argument("--toolchain", metavar="NAME", help="the rustup toolchain, such as nightly")
    parser.add_argument("--cargo-arg", action="append", default=[], metavar="ARG",
                        help="any other cargo option, as --cargo-arg=--profile=ci")
    parser.add_argument("--lib", action="store_true", help="only the library's unit tests")
    parser.add_argument("--test", action="append", default=[], metavar="NAME",
                        help="only this integration test file; repeatable")
    parser.add_argument("--timeout", type=float, metavar="SECONDS", help="stop a cargo command after this long")
    parser.add_argument("--wsl", metavar="DISTRIBUTION", help="on Windows: do it on Linux, in this WSL distribution")
    parser.add_argument("--wsl-user", metavar="USER", help="the Linux user for --wsl")


def cargo_options(a):
    switches = ("all_features", "no_default_features", "release", "locked", "offline")
    return [*(x for p in a.package for x in ("-p", p)), *([] if a.package else ["--workspace"]),
            *(x for f in a.features for x in ("--features", f)), *(["--target", a.target] if a.target else []),
            *("--" + s.replace("_", "-") for s in switches if getattr(a, s)), *a.cargo_arg]


def test_command(a, name, program_arguments):
    """cargo test for the chosen tests. It goes on after a failed test program, so the totals are complete."""
    chosen = [*(["--lib"] if a.lib else []), *(x for t in a.test for x in ("--test", t))]
    after = [*([name] if name else []), *program_arguments]
    return ["test", "--no-fail-fast", "--message-format=json", *cargo_options(a), *chosen,
            *(["--", *after] if after else [])]


def shown(path):
    """A path as the reader can open it: a Linux path of a WSL run in the form Windows takes."""
    if os.environ.get(IN_WSL) and os.environ.get("WSL_DISTRO_NAME"):
        drive = re.match(r"/mnt/([a-z])/(.*)", str(path))
        if drive:
            return f"{drive[1].upper()}:\\" + drive[2].replace("/", "\\")
        return "\\\\wsl.localhost\\" + os.environ["WSL_DISTRO_NAME"] + str(path).replace("/", "\\")
    return str(path)


def split(argv):
    """The script's own arguments, and those after -- that belong to the test programs."""
    at = argv.index("--") if "--" in argv else len(argv)
    return argv[:at], argv[at + 1:]


def run_in_wsl(script, a, argv, parser, files=False):
    """Start the same script with the same arguments inside WSL and return its exit status: 2 when it could not start."""
    if os.name != "nt" or not shutil.which("wsl.exe"):
        raise Refusal("--wsl needs Windows with WSL")
    base = ["wsl.exe", "-d", a.wsl, *(["-u", a.wsl_user] if a.wsl_user else []), "--exec"]
    command = [*base, "bash", "-lc", WSL_START, "start", marked(script), *wsl_arguments(argv, a.project, parser, files)]
    env = {**os.environ, "WSL_UTF8": "1"}  # for the messages of wsl.exe itself
    code = subprocess.run(command, stdin=subprocess.DEVNULL, creationflags=HIDDEN, env=env).returncode
    wait_for_clock(base)
    return code if code in (0, 1) else 2


def marked(path):
    return "p:" + str(Path(path).resolve()).replace("\\", "/")


def wsl_arguments(argv, project, parser, files=False):
    """The arguments for the run inside WSL, each marked as a path or as text; the options for Windows are left out. `files`
    says whether an argument that belongs to no option is a file. The parser knows which options take the next argument."""
    (options, program), kept = split(argv), []
    takes = {name for action in parser._actions if action.nargs != 0 for name in action.option_strings}
    rest = iter(options)
    for x in rest:
        name, given, value = x.partition("=")
        if name in ("--wsl", "--wsl-user", "--project", "--log-dir"):
            value = value if given else next(rest)
            kept += ["t:" + name, marked(value)] if name == "--log-dir" else []
        elif x in takes:
            kept += ["t:" + x, "t:" + next(rest)]
        else:
            kept.append(marked(x) if files and not x.startswith("-") else "t:" + x)
    return [*kept, "t:--project", marked(project), *("t:" + x for x in (["--", *program] if program else []))]


def wait_for_clock(base):
    """A file saved on Windows right after the build must look newer than the build, or cargo in WSL would not rebuild
    it. WSL's clock can run ahead, so wait until the Windows clock has passed it."""
    before = time.time()
    done = subprocess.run([*base, "date", "+%s.%N"], stdin=subprocess.DEVNULL, capture_output=True,
                          creationflags=HIDDEN)
    try:
        ahead = float(done.stdout) - before
    except ValueError:
        return
    if ahead > 30:
        print(f"note: the clock in WSL is {ahead:.0f} s ahead of Windows, so cargo there can miss a change you save now")
    elif ahead > 0:
        time.sleep(ahead)
