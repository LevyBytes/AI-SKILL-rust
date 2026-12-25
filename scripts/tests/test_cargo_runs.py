"""Reading cargo's output, and the arguments for a run inside WSL. No cargo needed."""
import json
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import support  # noqa: E402,F401

import cargo_runs as cargo  # noqa: E402


def message(level, text, rendered=None):
    about = {"level": level, "message": text, "rendered": rendered or text}
    return json.dumps({"reason": "compiler-message", "message": about}, separators=(",", ":"), ensure_ascii=False)


def read(*lines, code=101):
    return cargo.read_output("\n".join(lines), cargo.Run(code, 1.0, Path("x.log")))


FINISHED = '{"reason":"build-finished","success":true}'


class Output(unittest.TestCase):
    def test_each_message_counts_once_and_summaries_do_not(self):
        run = read(message("warning", "unused", "warning: unused\n --> a.rs"), message("warning", "unused", "warning: unused\n --> a.rs"),
                   message("error", "mismatched types"), message("error", "aborting due to 1 previous error"),
                   message("warning", "1 warning emitted"), message("error: internal compiler error", "ice"),
                   message("failure-note", "For more information"), '{"reason":"build-finished","success":false}')
        self.assertEqual((run.count("error"), run.count("warning"), run.built), (2, 1, False))

    def test_lines_after_the_build_belong_to_the_programs(self):
        run = read(FINISHED, message("error", "printed by a test"), "test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out")
        self.assertEqual(run.count("error"), 0)
        self.assertEqual(cargo.read_tests(run).passed, 1)

    def test_a_separator_inside_a_message_does_not_split_it(self):
        self.assertEqual(read(message("error", "a\u2028b"), FINISHED).diagnostics[0]["text"], "a\u2028b")

    def test_totals_and_failures_over_several_programs(self):
        run = read(FINISHED, "running 2 tests", "test a::fails ... FAILED", "test a::works ... ok", "", "failures:", "",
                   "---- a::fails stdout ----", "said this", "    indented", "", "", "failures:", "    a::fails", "",
                   "test result: FAILED. 1 passed; 1 failed; 0 ignored; 0 measured; 3 filtered out; finished in 0.00s", "",
                   "     Running tests/b.rs", "test result: ok. 4 passed; 0 failed; 2 ignored; 0 measured; 0 filtered out")
        tests = cargo.read_tests(run)
        self.assertEqual((tests.passed, tests.failed, tests.ignored), (5, 1, 2))
        self.assertEqual({k: v.strip() for k, v in tests.failures.items()}, {"a::fails": "said this\n    indented"})

    def test_cargo_errors_leave_out_what_the_compiler_said_already(self):
        run = read("error: could not compile `a` (lib) due to 1 previous error", "", "error: failed to run custom build command for `b`", "",
                   "Caused by:", "  exit code: 1", "warning: build failed, waiting")
        errors = cargo.cargo_errors(run)
        self.assertEqual(len(errors), 1)
        self.assertIn("exit code: 1", errors[0])

    def test_a_crash_shows_what_came_before_it(self):
        run = read(FINISHED, "running 1 test", "thread 'x' has overflowed its stack", "error: test failed, to rerun pass `--lib`", "",
                   "Caused by:", "  process didn't exit successfully")
        self.assertIn("has overflowed its stack", cargo.cargo_errors(run)[0])

    def test_a_chain_of_causes_is_shown_once(self):
        run = read("error: failed to get `a`", "", "Caused by:", "  failed to load", "", "Caused by:", "  no such file")
        self.assertEqual(cargo.cargo_errors(run),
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
        self.assertEqual(read("\x1b[1m\x1b[31merror\x1b[0m: x").lines, ["error: x"])


class Wsl(unittest.TestCase):
    def test_paths_are_marked_and_windows_options_left_out(self):
        argv = ["test", "--wsl", "Ubuntu", "--wsl-user=me", "--project", "old", "undo.json", "-p", "core", "--", "--wsl"]
        got = cargo.wsl_arguments(argv, Path("here"), ["undo.json"])
        here = str(Path("here").resolve()).replace("\\", "/")
        undo = str(Path("undo.json").resolve()).replace("\\", "/")
        self.assertEqual(got, ["test", f"win:{undo}", "-p", "core", "--project", f"win:{here}", "--", "--wsl"])

    def test_a_log_folder_is_a_path_and_a_filter_is_not(self):
        logs = str(Path("logs").resolve()).replace("\\", "/")
        for given in (["--log-dir", logs], [f"--log-dir={logs}"]):
            got = cargo.wsl_arguments([*given, "--filter", "None"], Path("here"))
            self.assertEqual(got[:4], ["--log-dir", f"win:{logs}", "--filter", "None"])

    @unittest.skipUnless(os.name == "nt", "--wsl is for Windows")
    def test_a_run_that_wsl_cannot_start_is_no_result(self):
        for code, status in ((0, 0), (1, 1), (2, 2), (127, 2), (4294967295, 2)):
            with mock.patch.object(cargo.subprocess, "run", return_value=mock.Mock(returncode=code, stdout=b"")), \
                    mock.patch.object(cargo.shutil, "which", return_value="wsl.exe"):
                found = cargo.run_in_wsl(__file__, mock.Mock(wsl="x", wsl_user=None, project="."), [])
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
