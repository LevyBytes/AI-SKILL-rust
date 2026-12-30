"""Reading cargo's output, and the arguments for a run inside WSL. No cargo needed."""
import json
import os
import shutil
import subprocess
import sys
import time
import tracemalloc
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import support  # noqa: E402,F401

import cargo_runs as cargo  # noqa: E402
import revert_check  # noqa: E402
import rust_check  # noqa: E402


def message(level, text, rendered=None):
    about = {"level": level, "message": text, "rendered": rendered or text}
    return json.dumps({"reason": "compiler-message", "message": about}, separators=(",", ":"), ensure_ascii=False)


def read(*lines, code=101):
    run = cargo.Run(code, 1.0)
    reader = cargo.Reader(run)
    run.shown = [reader.read(line) for line in lines]
    reader.finish()
    return run


def summary(passed=0, failed=0, ignored=0, filtered=0):
    return f"test result: ok. {passed} passed; {failed} failed; {ignored} ignored; 0 measured; {filtered} filtered out"


FINISHED = '{"reason":"build-finished","success":true}'


class Output(unittest.TestCase):
    def test_a_program_that_could_not_start(self):
        missing = "  could not execute process `no-such-runner 'demo.exe'` (never executed)"
        run = read(FINISHED, "     Running unittests src/lib.rs (demo.exe)", "error: test failed, to rerun pass `--lib`", "", "Caused by:", missing,
                   "", "Caused by:", "  program not found")
        self.assertEqual(run.unstarted, [missing.strip()])
        self.assertIn("program not found", run.errors[0])
        run = read(FINISHED, "   Doc-tests demo", "", "running 1 test", "test src/lib.rs - f (line 1) ... FAILED", "", "failures:", "",
                   "---- src/lib.rs - f (line 1) stdout ----", "Couldn't run the test: program not found", "", "failures:",
                   "    src/lib.rs - f (line 1)", "", summary(failed=1))
        self.assertEqual(run.unstarted, ["Couldn't run the test: program not found"])
        run = read(FINISHED, "   Doc-tests demo", "", "running 1 test", "test src/lib.rs - f (line 1) ... FAILED", "", "failures:", "",
                   "---- src/lib.rs - f (line 1) stdout ----", "Test executable failed (exit status: 101).", "", "stderr:",
                   "Couldn't run the test: x", "", "", "", "failures:", "    src/lib.rs - f (line 1)", "", summary(failed=1))
        self.assertEqual(run.unstarted, [], "rustdoc writes a line of its own above what the doctest printed")
        crash = "  process didn't exit successfully: `demo.exe` (exit code: 0xc0000409, STATUS_STACK_BUFFER_OVERRUN)"
        run = read(FINISHED, "     Running tests/a.rs", "running 1 test", "error: test failed, to rerun pass `--lib`", "", "Caused by:", crash)
        self.assertEqual(run.unstarted, [])
        run = read(FINISHED, "     Running tests/a.rs", "running 1 test", "test a ... FAILED", "failures:", "---- a stdout ----", "Caused by:", missing,
                   "---- b stdout ----", "Couldn't run the test: x", "failures:", "    a", "    b", summary(failed=2))
        self.assertEqual(run.unstarted, [], "a test can print such lines too")

    def test_a_doctest_that_does_not_compile(self):
        start = (FINISHED, "   Doc-tests demo", "", "running 1 test", "test src/lib.rs - f (line 1) ... FAILED", "", "failures:", "")
        own, end = "---- src/lib.rs - f (line 1) stdout ----", ("", "failures:", "    src/lib.rs - f (line 1)", "", summary(failed=1))
        errors = ("error[E0433]: cannot find module `missing`", " --> src/lib.rs:2:1", "", "error: aborting due to 1 previous error", "")
        why, says = "For more information about this error, try `rustc --explain E0433`.", "Couldn't compile the test."
        for lines in ((own, *errors, says), (own, *errors, why, says), (*errors, why, says + "Test executable failed (exit code: 101).")):
            run = read(*start, *lines, *end)  # the last one is how --nocapture shows it
            self.assertEqual(len(run.uncompiled), 1, lines)
            self.assertIn("E0433", run.uncompiled[0])
        for lines in ((own, "Test executable failed (exit code: 101).", "", "stdout:", says), (own, "Test executable failed (exit code: 101).", says),
                      (own, "Test compiled successfully, but it's marked `compile_fail`.")):
            self.assertEqual(read(*start, *lines, *end).uncompiled, [], "a doctest can print that line itself")
        unit = (FINISHED, "     Running tests/a.rs", "running 1 test", "test a ... FAILED", "failures:", "---- a stdout ----", *errors, says)
        self.assertEqual(read(*unit, *end).uncompiled, [], "a test can print such lines too")

    def test_how_many_programs_started(self):
        run = read(FINISHED, "     Running tests/a.rs", summary(passed=1), "     Running tests/own.rs", "   Doc-tests demo", summary(), code=0)
        self.assertEqual((run.tests.started, run.tests.programs), (3, 2))

    def test_each_message_counts_once_and_summaries_do_not(self):
        run = read(message("warning", "unused", "warning: unused\n --> a.rs"), message("warning", "unused", "warning: unused\n --> a.rs"),
                   message("error", "mismatched types"), message("error", "aborting due to 1 previous error"),
                   message("warning", "1 warning emitted"), message("error: internal compiler error", "ice"),
                   message("failure-note", "For more information"), '{"reason":"build-finished","success":false}')
        self.assertEqual((run.count("error"), run.count("warning"), run.built), (2, 1, False))

    def test_lines_after_the_build_belong_to_the_programs(self):
        run = read(FINISHED, message("error", "printed by a test"), "test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out")
        self.assertEqual(run.count("error"), 0)
        self.assertEqual(run.tests.passed, 1)

    def test_totals_and_failures_over_several_programs(self):
        run = read(FINISHED, "running 2 tests", "test a::fails ... FAILED", "test a::works ... ok", "", "failures:", "",
                   "---- a::fails stdout ----", "said this", "    indented", "", "", "failures:", "    a::fails", "",
                   "test result: FAILED. 1 passed; 1 failed; 0 ignored; 0 measured; 3 filtered out; finished in 0.00s", "",
                   "     Running tests/b.rs", "test result: ok. 4 passed; 0 failed; 2 ignored; 0 measured; 0 filtered out")
        tests = run.tests
        self.assertEqual((tests.passed, tests.failed, tests.ignored, tests.filtered, tests.programs), (5, 1, 2, 3, 2))
        self.assertEqual({k: str(v) for k, v in tests.failures.items()}, {("", "a::fails"): "said this\n    indented"})

    def test_the_same_name_in_two_programs(self):
        def failing(program, text):
            return [f"     Running {program}", "running 1 test", "", "failures:", "", "---- adds stdout ----", text, "error: said by a test",
                    "", "failures:", "    adds", "", summary(failed=1)]
        run = read(FINISHED, *failing("unittests src/lib.rs (a.exe)", "one"), *failing("tests/b.rs (b.exe)", "two"),
                   "   Doc-tests demo", "failures:", "    src/lib.rs - f (line 3)")
        self.assertEqual({k: str(v).split("\n")[0] for k, v in run.tests.failures.items()}, {
            ("unittests src/lib.rs (a.exe)", "adds"): "one", ("tests/b.rs (b.exe)", "adds"): "two",
            ("Doc-tests demo", "src/lib.rs - f (line 3)"): ""})
        self.assertEqual(run.errors, [])

    def test_the_output_of_passed_tests_is_no_failure(self):
        run = read(FINISHED, "successes:", "", "---- good stdout ----", "fine", "", "", "successes:", "    good", "",
                   "failures:", "", "---- bad stdout ----", "broken", "", "", "failures:", "    bad", "", summary(1, 1),
                   "failures:", "    other", summary(0, 1))
        self.assertEqual({name: str(text) for (_, name), text in run.tests.failures.items()}, {"bad": "broken", "other": ""})

    def test_a_long_text_keeps_its_start_and_its_end(self):
        lines = [str(n) for n in range(1000)]
        short = cargo.clip("\n".join(lines), 12).split("\n")
        self.assertEqual(short, [*lines[:4], "... 988 lines left out; the log has them", *lines[-8:]])
        self.assertEqual(cargo.clip("\n".join(lines[:12]), 12), "\n".join(lines[:12]))

    def test_cargo_errors_leave_out_what_the_compiler_said_already(self):
        run = read("error: could not compile `a` (lib) due to 1 previous error", "", "error: failed to run custom build command for `b`", "",
                   "Caused by:", "  exit code: 1", "warning: build failed, waiting")
        self.assertEqual(len(run.errors), 1)
        self.assertIn("exit code: 1", run.errors[0])

    def test_a_crash_shows_what_came_before_it(self):
        run = read(FINISHED, "running 1 test", "thread 'x' has overflowed its stack", "error: test failed, to rerun pass `--lib`", "",
                   "Caused by:", "  process didn't exit successfully")
        self.assertIn("has overflowed its stack", run.errors[0])

    def test_a_chain_of_causes_is_shown_once(self):
        run = read("error: failed to get `a`", "", "Caused by:", "  failed to load", "", "Caused by:", "  no such file")
        self.assertEqual(run.errors,
                         ["error: failed to get `a`\n\nCaused by:\n  failed to load\n\nCaused by:\n  no such file"])

    def test_cargo_words_warnings_of_its_own(self):
        run = read("warning: Cargo.toml: unused manifest key: profile.x", "warning: `a` (manifest) generated 1 warning",
                   "warning: unused dependency", " --> Cargo.toml:8:1", "  |", "8 | b = \"1\"", "   Compiling a v0.1.0",
                   "warning: a@0.1.0: said by build.rs", "warning: build failed, waiting for other jobs to finish...",
                   FINISHED, "warning: printed by a test")
        self.assertEqual([d["text"] for d in run.diagnostics], [
            "warning: Cargo.toml: unused manifest key: profile.x",
            "warning: unused dependency\n --> Cargo.toml:8:1\n  |\n8 | b = \"1\"", "warning: a@0.1.0: said by build.rs"])

    def test_colors_are_removed(self):
        self.assertEqual(read("\x1b[1m\x1b[31merror\x1b[0m: x").shown, ["error: x"])

    def test_every_form_of_a_difference_names_the_file(self):
        for line in ("Diff in /x/a b.rs:12:", "Diff in /x/a b.rs at line 12:", "Diff in \\\\?\\/x/a b.rs:12:"):
            self.assertEqual(list(read(line, line).unformatted), ["/x/a b.rs"])


class Programs(support.Folder):
    """run_cargo with a Python program in the place of cargo."""

    def run_program(self, code):
        with mock.patch.object(cargo, "cargo_program", return_value=[sys.executable, "-c", code]):
            return cargo.run_cargo([], self.folder, self.folder / "logs/x.log")

    def test_a_separator_inside_a_message_does_not_split_it(self):
        line = message("error", "a\u2028b")
        run = self.run_program(f"import sys; sys.stdout.buffer.write({(line + chr(10) + FINISHED).encode()!r})")
        self.assertEqual((run.diagnostics[0]["text"], run.built), ("a\u2028b", True))

    def test_a_very_long_output_is_not_held_in_memory(self):
        code = f"print({FINISHED!r})\nfor i in range(300): print(('x' * 99 + chr(10)) * 1000, end='')\nprint({summary(passed=7)!r})"
        tracemalloc.start()
        self.addCleanup(tracemalloc.stop)
        run = self.run_program(code)
        self.assertLess(tracemalloc.get_traced_memory()[1], 5_000_000)
        self.assertEqual(run.tests.passed, 7)
        with open(self.folder / "logs/x.log", encoding="utf-8") as log:
            self.assertEqual(sum(line == "x" * 99 + "\n" for line in log), 300_000)

    def test_a_program_that_goes_on_printing_does_not_hold_the_result(self):
        endless = ("import time\nend = time.monotonic() + 8\nwhile time.monotonic() < end:\n"
                   "    print('x\\n' * 3000, flush=True); time.sleep(0.004)")
        began = time.monotonic()
        self.run_program(f"import subprocess, sys, time; subprocess.Popen([sys.executable, '-c', {endless!r}], stdout=sys.stdout, "
                         f"creationflags={cargo.HIDDEN}); time.sleep(0.5)")
        self.assertIn("x\n", (self.folder / "logs/x.log").read_text("utf-8"))
        self.assertLess(time.monotonic() - began, 6)


class Wsl(support.Folder):
    def test_paths_are_marked_and_windows_options_left_out(self):
        argv = ["--wsl", "Ubuntu", "--wsl-user=me", "--project", "old", "undo.json", "-p", "core", "--", "--wsl"]
        got = cargo.wsl_arguments(argv, Path("here"), revert_check.parser(), files=True)
        here = str(Path("here").resolve()).replace("\\", "/")
        undo = str(Path("undo.json").resolve()).replace("\\", "/")
        self.assertEqual(got, [f"p:{undo}", "t:-p", "t:core", "t:--project", f"p:{here}", "t:--", "t:--wsl"])
        same = ["--test", "undo.json", "--release", "undo.json", "--filter", "undo.json", "-pundo.json", "--features=undo.json", "--timeout", "5"]
        got = cargo.wsl_arguments(same, Path("here"), revert_check.parser(), files=True)
        self.assertEqual(got[:-2], [f"p:{undo}" if i == 3 else f"t:{x}" for i, x in enumerate(same)], "only the edits are a file")
        steps = ["fmt", "--set", "fmt", "test"]
        self.assertEqual(cargo.wsl_arguments(steps, Path("here"), rust_check.parser())[:-2], [f"t:{x}" for x in steps])

    @unittest.skipUnless(shutil.which("bash") and os.name != "nt", "needs bash and its own way of starting programs")
    def test_every_argument_arrives_as_it_was_given(self):
        given = ["p:foo", "t:foo", "win:foo", "", "a b", "$HOME", "*", "line\nbreak", "\\", "'\""]
        script = self.put("show_arguments.py", "import json, sys; print(json.dumps(sys.argv[1:]))")
        start = 'wslpath() { echo "/translated$2"; }; ' + cargo.WSL_START
        marked = [f"t:{script}", *cargo.wsl_arguments(["x", "--", *given], Path("/here"), rust_check.parser())]
        done = subprocess.run(["bash", "-c", start, "start", *marked], capture_output=True, text=True)
        self.assertEqual(json.loads(done.stdout), ["x", "--project", "/translated/here", "--", *given], done.stderr)

    def test_a_log_folder_is_a_path_and_a_filter_is_not(self):
        logs = str(Path("logs").resolve()).replace("\\", "/")
        for given in (["--log-dir", logs], [f"--log-dir={logs}"]):
            got = cargo.wsl_arguments([*given, "--filter", "None"], Path("here"), rust_check.parser())
            self.assertEqual(got[:4], ["t:--log-dir", f"p:{logs}", "t:--filter", "t:None"])

    @unittest.skipUnless(os.name == "nt", "--wsl is for Windows")
    def test_a_run_that_wsl_cannot_start_is_no_result(self):
        for code, status in ((0, 0), (1, 1), (2, 2), (127, 2), (4294967295, 2)):
            with mock.patch.object(cargo.subprocess, "run", return_value=mock.Mock(returncode=code, stdout=b"")), \
                    mock.patch.object(cargo.shutil, "which", return_value="wsl.exe"):
                found = cargo.run_in_wsl(__file__, mock.Mock(wsl="x", wsl_user=None, project="."), [], rust_check.parser())
            self.assertEqual(found, status)

    def test_linux_paths_are_shown_in_the_form_windows_opens(self):
        with mock.patch.dict(os.environ, {cargo.IN_WSL: "1", "WSL_DISTRO_NAME": "Ubuntu"}):
            self.assertEqual(cargo.shown("/mnt/d/dev/x"), "D:\\dev\\x")
            self.assertEqual(cargo.shown("/home/me/x"), "\\\\wsl.localhost\\Ubuntu\\home\\me\\x")
        with mock.patch.dict(os.environ):
            os.environ.pop(cargo.IN_WSL, None)
            self.assertEqual(cargo.shown("/home/me/x"), "/home/me/x")

    def test_a_run_inside_wsl_gets_its_own_target_folder(self):
        with mock.patch.dict(os.environ, {cargo.IN_WSL: "1"}):
            os.environ.pop("CARGO_TARGET_DIR", None)
            one, two = (cargo.environment(Path(p))["CARGO_TARGET_DIR"] for p in ("/a/demo", "/b/demo"))
            self.assertNotEqual(one, two)
            os.environ["CARGO_TARGET_DIR"] = "mine"
            self.assertEqual(cargo.environment(Path("/a/demo"))["CARGO_TARGET_DIR"], "mine")


class Target(support.Folder):
    def test_a_new_target_folder_is_marked_as_a_cache(self):
        about = {"target_directory": str(self.folder / "deep/target")}
        folder = cargo.target_folder(about)
        self.assertTrue((folder / "CACHEDIR.TAG").read_bytes().startswith(b"Signature: 8a477f597d28d172789f06886806bc55"))
        (folder / "CACHEDIR.TAG").unlink()
        self.assertEqual(list(cargo.target_folder(about).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
