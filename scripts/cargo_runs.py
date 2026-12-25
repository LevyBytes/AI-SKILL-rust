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
from dataclasses import dataclass, field
from pathlib import Path

HIDDEN = getattr(subprocess, "CREATE_NO_WINDOW", 0)
IN_WSL = "RUST_SCRIPTS_IN_WSL"  # set by the Windows side when it starts a script again inside WSL
QUIET = {"CARGO_TERM_COLOR": "never", "CARGO_TERM_PROGRESS_WHEN": "never", "CARGO_TERM_QUIET": "false"}
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
SUMMARY = re.compile(r"aborting due to|\d+ warnings? emitted")
RESULT = re.compile(r"test result: \w+\. (\d+) passed; (\d+) failed; (\d+) ignored; \d+ measured; (\d+) filtered out")
HEADING = re.compile(r"\s+(?:Running|Doc-tests|Compiling|Checking|Documenting|Finished|Blocking) ")
OWN_SUMMARY = re.compile(r"warning: (?:`[^`]+` \([^)]*\) generated \d|build failed, waiting)")
DETAIL = re.compile(r"\s*(?:-->|:::|\||=|\d+ +\|)")  # the lines that belong to a warning of cargo's own
MAX_LINES = 40

# Runs in bash inside WSL: turns the arguments that marked() made into Linux paths, then starts the script.
WSL_START = ('args=(); for a in "$@"; do case "$a" in win:*) a=$(wslpath -u "${a#win:}") || exit 2 ;; esac; '
             'args+=("$a"); done; '
             'export RUST_SCRIPTS_IN_WSL=1 PATH="$PATH:$HOME/.cargo/bin"; exec python3 -B "${args[@]}" 2>&1')


class Refusal(ValueError):
    """The request cannot be carried out; the message says why."""


@dataclass
class Run:
    """One finished cargo command."""
    code: int | None  # None when the time limit stopped it
    seconds: float
    log: Path
    diagnostics: list[dict] = field(default_factory=list)  # level and text, each distinct message once
    artifacts: list[dict] = field(default_factory=list)
    built: bool | None = None  # cargo's own word on the build; None when it never said
    lines: list[str] = field(default_factory=list)  # everything that is not a JSON message
    log_lines: list[str] = field(default_factory=list)  # the same, with each message as the compiler words it

    @property
    def ok(self):
        return self.code == 0

    def count(self, level):
        return sum(d["level"] == level for d in self.diagnostics)


@dataclass
class Tests:
    """What the test programs of one run reported."""
    passed: int = 0
    failed: int = 0
    ignored: int = 0
    failures: dict[str, str] = field(default_factory=dict)  # name: what the test printed
    programs: int = 0  # how many programs reported totals; one with a main function of its own may not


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
    """cargo metadata as a dictionary. With --no-deps it reads the manifests only and writes nothing."""
    command = [*cargo_program(toolchain), "metadata", "--format-version", "1", *options]
    done = subprocess.run(command, cwd=project, env=environment(project), stdin=subprocess.DEVNULL, capture_output=True,
                          creationflags=HIDDEN)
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
    leaves running can hold a pipe open, and cargo's end would never be seen."""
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
    run = read_output(raw.read_bytes().decode("utf-8", "replace"), Run(code, time.monotonic() - began, log))
    head = f"$ cargo {' '.join(arguments)}\n(in {project})\n\n"
    end = "stopped at the time limit" if code is None else f"exit code {code}"
    log.write_text(head + "\n".join(run.log_lines) + f"\n\n{end} after {run.seconds:.1f} s\n", encoding="utf-8")
    try:
        raw.unlink()
    except OSError:
        pass  # a program left running can still hold it on Windows
    return run


def read_output(text, run):
    """Separate cargo's JSON messages from the rest, and find the warnings that cargo words itself."""
    seen, building, own = set(), True, []
    for line in text.split("\n"):
        line = ANSI.sub("", line.rstrip("\r"))
        if building and line.startswith('{"reason":'):
            try:
                message = json.loads(line)
            except ValueError:
                message = {}
            kind = message.get("reason")
            if kind == "compiler-message":
                add_diagnostic(run, message["message"], seen)
                run.log_lines.append((message["message"].get("rendered") or message["message"]["message"]).rstrip())
            elif kind == "compiler-artifact":
                run.artifacts.append(message)
            elif kind == "build-finished":
                run.built = message["success"]
                building = False
            if kind:
                continue
        run.lines.append(line)
        run.log_lines.append(line)
        if building and line.startswith("warning: ") and not OWN_SUMMARY.match(line):
            own.append([line])
            inside = True
        elif own and inside and DETAIL.match(line):
            own[-1].append(line)
        else:
            inside = False
    for block in own:
        add_diagnostic(run, {"level": "warning", "message": block[0], "rendered": "\n".join(block)}, seen)
    return run


def add_diagnostic(run, message, seen):
    text = (message.get("rendered") or message["message"]).strip()
    level = "error" if message["level"].startswith("error") else message["level"]
    if level in ("error", "warning") and not SUMMARY.match(message["message"]) and text not in seen:
        seen.add(text)
        run.diagnostics.append({"level": level, "text": text})


def cargo_errors(run):
    """The errors that cargo words itself, such as a bad manifest, a failed build script or a crashed test program."""
    found, block = [], None
    for i, line in enumerate(run.lines):
        if line.startswith("error"):
            block = [line]
            found.append(block)
        elif block is not None:
            if line.startswith(("warning", "test ", "running ", "note: test exited")) or HEADING.match(line):
                block = None
            else:
                block.append(line)
                if line == "Caused by:" and block.count(line) == 1:  # a crash says why just before cargo's own message
                    block[:0] = last_lines(run.lines[:i - 2])
    texts = ["\n".join(b).strip() for b in found]
    known = re.compile(r"error: (?:could not compile|(?:doc)?test failed|\d+ targets? failed|test run failed)")
    return [t for t in texts if "Caused by:" in t or not known.match(t)]


def last_lines(lines, count=6):
    return [x for x in lines[-60:] if x.strip() and not HEADING.match(x)][-count:]


def read_tests(run):
    """Totals over every test program of the run, and the output of each failed test."""
    tests, name, listing = Tests(), None, False
    for line in run.lines:
        result = RESULT.match(line)
        block = re.match(r"---- (.+) stdout ----$", line)
        if result:
            tests.passed += int(result[1])
            tests.failed += int(result[2])
            tests.ignored += int(result[3])
            tests.programs += 1
            name, listing = None, False
        elif block:
            name, listing = block[1], False
            tests.failures[name] = ""
        elif line == "failures:":
            name, listing = None, True
        elif listing and re.match(r"    \S", line):
            tests.failures.setdefault(line.strip(), "")
        elif name:
            tests.failures[name] += line + "\n"
    return tests


def clip(text, limit=MAX_LINES):
    lines = text.strip("\n").split("\n")
    if len(lines) <= limit:
        return "\n".join(lines)
    return "\n".join(lines[:limit]) + f"\n... {len(lines) - limit} more lines in the log"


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


def run_in_wsl(script, a, argv, paths=()):
    """Start the same script with the same arguments inside WSL and return its exit status: 2 when it could not start."""
    if os.name != "nt" or not shutil.which("wsl.exe"):
        raise Refusal("--wsl needs Windows with WSL")
    base = ["wsl.exe", "-d", a.wsl, *(["-u", a.wsl_user] if a.wsl_user else []), "--exec"]
    command = [*base, "bash", "-lc", WSL_START, "start", marked(script), *wsl_arguments(argv, a.project, paths)]
    env = {**os.environ, "WSL_UTF8": "1"}  # for the messages of wsl.exe itself
    code = subprocess.run(command, stdin=subprocess.DEVNULL, creationflags=HIDDEN, env=env).returncode
    wait_for_clock(base)
    return code if code in (0, 1) else 2


def marked(path):
    return "win:" + str(Path(path).resolve()).replace("\\", "/")


def wsl_arguments(argv, project, paths=()):
    """The arguments for the run inside WSL: paths marked for translation, the options for Windows left out."""
    (options, program), kept = split(argv), []
    rest = iter(options)
    for x in rest:
        name, given, value = x.partition("=")
        if name in ("--wsl", "--wsl-user", "--project", "--log-dir"):
            value = value if given else next(rest)
            kept += [name, marked(value)] if name == "--log-dir" else []
        else:
            kept.append(marked(x) if x in paths else x)
    return [*kept, "--project", marked(project), *(["--", *program] if program else [])]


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
