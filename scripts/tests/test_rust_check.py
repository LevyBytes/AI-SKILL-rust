"""Check rounds on real crates: the last line and the exit status must tell the truth."""
import contextlib
import io
import os
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from support import GOOD, TEST, Folder, needs_cargo, package  # noqa: E402

import cargo_runs as cargo  # noqa: E402
import apply_edits as edits  # noqa: E402
import project_hold as holds  # noqa: E402
import rust_check  # noqa: E402

FAILING = GOOD + TEST.replace("3);", '4, "sums");')


class SavedArguments(unittest.TestCase):
    def read(self, argv, saved):
        return rust_check.arguments(argv, saved)

    def test_always_default_and_sets(self):
        saved = {"always": ["--locked"], "default": ["test", "--", "--ignored"], "window": ["build", "--features", "window"]}
        a = self.read([], saved)
        self.assertEqual((a.steps, a.locked, a.program), (["test"], True, ["--ignored"]))
        a = self.read(["--set", "window", "test", "-p", "app"], saved)
        self.assertEqual((a.steps, a.features, a.package, a.locked, a.program), (["build", "test"], ["window"], ["app"], True, []))
        a = self.read(["fmt", "-p", "x", "clippy"], saved)
        self.assertEqual((a.steps, a.features, a.locked), (["fmt", "clippy"], [], True))
        saved = {"always": ["--locked", "--", "--test-threads=1"], "default": ["build"], "one": ["test", "--", "--ignored"]}
        a = self.read([], saved)
        self.assertEqual((a.steps, a.locked, a.program), (["build"], True, ["--test-threads=1"]))
        a = self.read(["--set", "one", "--", "name"], saved)
        self.assertEqual((a.steps, a.program), (["test"], ["--test-threads=1", "--ignored", "name"]))
        for argv, saved in (([], {}), (["--set", "one"], {"one": ["-p", "app"]}), ([], {"default": ["--locked"]})):
            self.assertEqual(self.read(argv, saved).steps, ["fmt", "clippy", "test"])

    def test_refused(self):
        for argv, saved, said in ((["--set", "x"], {"y": []}, "it has: y"), (["--set", "always"], {"always": []}, "no set named"),
                                  ([], {"default": "fmt"}, "list of strings"), (["lint"], {}, "unknown step lint"),
                                  ([], {"always": ["--project=x"]}, "cannot hold"), (["test", "--repeat", "0"], {}, "at least 1")):
            with self.assertRaises(cargo.Refusal) as caught:
                self.read(argv, saved)
            self.assertIn(said, str(caught.exception))


class Watching(unittest.TestCase):
    def test_a_revert_check_that_was_seen_stays_seen(self):
        """The steps and the thread look at the same time, and the steps get their answer last, from before the check began."""
        watch, looks = rust_check.Watch([Path("project")]), threading.Event()

        def without_fix(_):
            if threading.current_thread() is watch:
                looks.wait(5)
                return True
            looks.set()
            watch.join(5)
            return False
        with mock.patch.object(holds, "without_fix", without_fix):
            watch.start()
            self.assertTrue(watch.look())
            self.assertTrue(watch.look())


@needs_cargo
class Rounds(Folder):
    def check(self, *arguments):
        status, out = self.run_script("rust_check.py", *arguments)
        return status, out, out.strip().split("\n")[-1]

    def test_a_clean_project_passes(self):
        self.crate()
        status, out, last = self.check("--offline")
        self.assertEqual((status, last), (0, "RESULT: passed (fmt, clippy, test)"), out)
        self.assertIn("1 passed, 0 failed, 0 ignored", out)

    def test_every_step_runs_and_each_problem_is_shown_once(self):
        self.crate("pub fn add(a: i32, b: i32) -> i32 { a + b }\npub fn f() { let unused = 1; }\n" + TEST.replace("3);", '4, "sums");'))
        before = (self.folder / "src/lib.rs").read_bytes()
        status, out, last = self.check()
        self.assertEqual((status, last), (1, "RESULT: FAILED (fmt, test)"), out)
        self.assertRegex(out, r"fmt +FAILED .*1 file to format: src.lib\.rs")
        self.assertEqual(out.count("unused variable"), 1)
        self.assertIn("test tests::adds\n", out)
        self.assertIn("left: 3", out)
        self.assertEqual((self.folder / "src/lib.rs").read_bytes(), before)
        logs = Path(next(line for line in out.split("\n") if line.startswith("logs: "))[6:])
        self.assertIn("exit code 101", (logs / "3-test.log").read_text("utf-8"))

    def test_a_compile_error_fails_the_test_step(self):
        self.crate('pub fn n() -> u32 {\n    "x"\n}\n')
        status, out, last = self.check("test")
        self.assertEqual((status, last), (1, "RESULT: FAILED (test)"))
        self.assertIn("error[E0308]", out)
        self.assertNotIn("0 passed", out)

    def test_a_filter_that_matches_nothing_fails(self):
        self.crate(GOOD + TEST.replace("#[test]", "#[test]\n    #[ignore]"))
        self.assertIn("no test matched", self.check("test", "--filter", "nosuch")[1])
        status, out, _ = self.check("test", "--filter", "adds")
        self.assertEqual(status, 1)
        self.assertIn("add -- --ignored", out)
        status, out, _ = self.check("test", "--", "nosuch")
        self.assertEqual(status, 1, out)
        self.assertIn("no test matched", out)
        self.assertEqual(self.check("test", "--filter", "adds", "--", "--ignored")[0], 0)

    def test_a_name_after_the_dashes_in_a_project_without_tests(self):
        self.crate(GOOD)
        for given in (["requested", "--exact"], ["--test-threads", "2", "requested"], ["--color=never", "requested"]):
            status, out, last = self.check("test", "--", *given)
            self.assertEqual((status, last), (1, "RESULT: FAILED (test)"), out)
            self.assertIn("no test matched", out)
        for given in (["--test-threads", "2"], ["--skip", "slow"], ["--nocapture"]):
            self.assertEqual(self.check("test", "--", *given)[0], 0, given)
        self.crate(GOOD, more='\n[[test]]\nname = "own"\nharness = false\n')
        self.put("tests/own.rs", 'fn main() {\n    assert_eq!(std::env::args().nth(1).as_deref(), Some("requested"));\n}\n')
        status, out, _ = self.check("test", "--", "requested")
        self.assertEqual(status, 0, "a program without totals may know the name:\n" + out)
        self.put("src/lib.rs", GOOD + TEST)
        status, out, _ = self.check("test", "--", "requested")
        self.assertEqual(status, 0, "also when the name leaves out the tests of another program:\n" + out)

    def test_a_revert_check_before_the_round(self):
        self.crate()
        self.put("inner/x.rs", "")
        manifest = (self.folder / "Cargo.toml").read_text()
        hold = holds.Hold(self.folder)
        self.assertEqual(self.check("fmt")[0], 0, "no file is changed yet")
        hold.save(edits.plan([{"file": "Cargo.toml", "old": "[package]", "new": "[package"}], self.folder)[0])
        for text in (manifest, manifest.replace("[package]", "[package")):  # also when cargo cannot load the project without the fix
            self.put("Cargo.toml", text)
            for where in (".", "inner"):
                status, out, _ = self.check("fmt", "--project", where)
                self.assertEqual(status, 2, out)
                self.assertIn("revert_check.py --restore --project", out)
        hold.put_back()
        self.assertEqual(self.check("fmt")[0], 0, "the files are back")
        hold.release()

    def test_a_record_above_the_workspace_is_not_about_it(self):
        self.put("Cargo.toml", "[package\n")
        self.crate_in("project")
        hold = holds.Hold(self.folder)
        hold.write({"0": "x.rs"})
        self.addCleanup(hold.handle.close)
        status, out, _ = self.check("fmt", "--project", "project")
        self.assertEqual(status, 0, out)
        (self.folder / holds.FOLDER).chmod(0)
        self.addCleanup((self.folder / holds.FOLDER).chmod, 0o700)
        status, out, _ = self.check("fmt", "--project", "project")
        self.assertEqual(status, 0, out)

    def crate_in(self, name):
        self.put(f"{name}/Cargo.toml", package("demo", more="\n[workspace]\n"))
        self.put(f"{name}/src/lib.rs", GOOD)

    def test_a_revert_check_during_the_round(self):
        self.crate()
        for stays in (False, True):  # also when it has ended before the step has, however quickly
            seen, real = [], rust_check.run_step

            def run_step(*arguments):
                seen.append(arguments[0])
                hold = holds.Hold(self.folder)
                hold.save(edits.plan([{"file": "src/lib.rs", "old": "a + b", "new": "a - b"}], self.folder)[0])
                self.addCleanup(hold.handle.close)
                if not stays:
                    hold.put_back()
                    hold.release()
                return real(*arguments)
            with mock.patch.object(rust_check, "run_step", run_step), mock.patch("builtins.print") as printed:
                status = rust_check.check(["fmt", "clippy", "--project", str(self.folder)])
            self.assertEqual((status, seen), (2, ["fmt"]))
            self.assertIn("RESULT: none", printed.call_args[0][0])

    def test_a_log_folder_of_ones_own_is_never_cleared(self):
        self.crate()
        for i in range(3):
            self.put(f"mine/20200101-00000{i}-1/1-fmt.log", "x")
        with mock.patch.object(rust_check, "KEPT_LOGS", 1), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(rust_check.check(["check", "--project", str(self.folder), "--log-dir", str(self.folder / "mine")]), 0)
        self.assertEqual(len(os.listdir(self.folder / "mine")), 4)

    def test_the_logs_of_a_long_check_outlive_twenty_newer_ones(self):
        self.crate()
        check, logs = self.start_check("target/rust-check")
        ended = self.put("target/rust-check/20200101-000001-1/1-fmt.log", "x")
        with mock.patch.object(rust_check, "KEPT_LOGS", 1), contextlib.redirect_stdout(io.StringIO()), \
                mock.patch.dict(os.environ, {"CARGO_TARGET_DIR": str(self.folder / "target")}):
            self.assertEqual(rust_check.check(["check", "--project", str(self.folder)]), 0)
        self.assertEqual(((logs / "1-fmt.log").read_text(), ended.exists()), ("the output so far", False))

    def test_a_revert_check_of_a_member_outside_the_workspace_folder(self):
        self.put("ws/Cargo.toml", '[workspace]\nmembers = ["one", "../outside"]\nresolver = "2"\n')
        self.put("ws/one/Cargo.toml", package("one"))
        self.put("ws/one/src/lib.rs", GOOD)
        self.put("outside/Cargo.toml", package("outside", more='workspace = "../ws"\n'))
        self.put("outside/src/lib.rs", GOOD)
        self.assertEqual(self.check("fmt", "--project", "ws")[0], 0)
        hold = holds.Hold(self.folder / "outside")
        self.addCleanup(hold.handle.close)
        hold.save(edits.plan([{"file": "src/lib.rs", "old": "a + b", "new": "a - b"}], self.folder / "outside")[0])
        for project in ("ws", "ws/one", "outside"):
            status, out, _ = self.check("fmt", "--project", project)
            self.assertEqual(status, 2, out)
            self.assertIn(f"--restore --project {self.folder / 'outside'}", out)

    def test_a_round_leaves_nothing_in_the_project(self):
        self.crate()
        self.check("test")
        self.assertEqual(sorted(p.name for p in self.folder.iterdir()), ["Cargo.lock", "Cargo.toml", "src", "target"])

    def test_a_test_program_without_totals(self):
        self.crate(more='\n[[test]]\nname = "own"\nharness = false\n')
        self.put("tests/own.rs", "fn main() {}\n")
        status, out, _ = self.check("test", "--test", "own")
        self.assertEqual(status, 0, out)
        self.assertIn("gave no totals", out)
        self.assertEqual(self.check("test", "--test", "own", "--filter", "nosuch")[0], 1)

    def test_totals_cover_every_test_program(self):
        self.crate(FAILING)
        self.put("tests/outside.rs", "#[test]\nfn works() {\n    assert_eq!(demo::add(2, 2), 4);\n}\n")
        self.assertIn("1 passed, 1 failed", self.check("test")[1])
        self.put("tests/outside.rs", 'mod tests {\n    #[test]\n    fn adds() {\n        panic!("from outside");\n    }\n}\n')
        out = self.check("test")[1]
        self.assertRegex(out, r"test tests::adds in unittests src.lib\.rs .*\n(.*\n)+?.*left: 3")
        self.assertRegex(out, r"test tests::adds in tests.outside\.rs .*\n(.*\n)+?from outside")

    def test_denied_warnings(self):
        self.crate("fn unused() {}\n")
        self.assertEqual(self.check("check")[0], 0)
        status, out, _ = self.check("check", "--deny-warnings")
        self.assertEqual(status, 1)
        self.assertIn("1 warning; warnings are denied", out)
        self.crate(more="\n[profile.release]\nnonsense = 1\n")
        self.assertIn("unused manifest key", self.check("check")[1])
        self.assertEqual(self.check("check", "--deny-warnings")[0], 1)

    def test_repeats_count_the_failed_runs(self):
        body = ('let n = std::fs::read_to_string("count").map_or(0, |t| t.len());\n        '
                'std::fs::write("count", "x".repeat(n + 1)).unwrap();\n        assert!(n % 2 == 0, "odd run");')
        self.crate(GOOD + TEST.replace("assert_eq!(add(1, 2), 3);", body))
        status, out, _ = self.check("test", "--lib", "--repeat", "4")
        self.assertEqual(status, 1)
        self.assertIn("2 of 4 runs failed", out)
        self.assertIn("test tests::adds (failed in 2 of 4 runs)", out)

    def test_a_run_that_cannot_start_is_not_repeated(self):
        self.crate()
        self.assertIn("1 of 1 runs failed", self.check("test", "--test", "nosuch", "--repeat", "3")[1])

    def test_the_time_limit_ends_the_test_program(self):
        beat = ('for i in 0..1200 {\n            std::fs::write("beat", i.to_string()).unwrap();\n'
                '            std::thread::sleep(std::time::Duration::from_millis(100));\n        }')
        self.crate(GOOD + TEST.replace("assert_eq!(add(1, 2), 3);", beat))
        self.check("test", "--cargo-arg=--no-run")
        status, out, _ = self.check("test", "--timeout", "4")
        self.assertEqual(status, 1)
        self.assertIn("stopped after 4 s", out)
        last = (self.folder / "beat").read_bytes()
        time.sleep(1)
        self.assertEqual((self.folder / "beat").read_bytes(), last)

    def test_a_program_left_running_does_not_hold_the_check(self):
        python = sys.executable.replace("\\", "/")
        body = f'std::process::Command::new("{python}").args(["-c", "import time; time.sleep(40)"]).spawn().unwrap();'
        self.crate(GOOD + TEST.replace("assert_eq!(add(1, 2), 3);", body))
        status, out, _ = self.check("test", "--lib", "--timeout", "30")
        self.assertEqual(status, 0, out)

    def test_saved_arguments_and_the_built_program(self):
        self.crate(more='\n[features]\nwindow = []\n\n[package.metadata.rust-check]\nwindow = ["build", "--features", "window"]\n')
        self.put("src/main.rs", '#[cfg(not(feature = "window"))]\ncompile_error!("needs window");\n\nfn main() {}\n')
        self.assertEqual(self.check("build")[0], 1)
        status, out, last = self.check("--set", "window")
        self.assertEqual((status, last), (0, "RESULT: passed (build)"), out)
        self.assertRegex(out, r"demo(\.exe)? \(\d+\.\d MB\)")

    def test_formatting_stays_inside_the_workspace(self):
        self.put("neighbor/Cargo.toml", package("neighbor"))
        self.put("neighbor/src/lib.rs", "pub fn  ugly( ){}\n")
        self.put("here/Cargo.toml", package("demo", more='\n[dependencies]\nneighbor = { path = "../neighbor" }\n'))
        self.put("here/src/lib.rs", GOOD)
        self.assertEqual(self.check("fmt", "--project", "here")[0], 0)

    def test_no_project_and_a_bad_manifest(self):
        status, out, _ = self.check()
        self.assertEqual(status, 2)
        self.assertIn("could not find `Cargo.toml`", out)
        self.put("Cargo.toml", "[package\n")
        self.assertEqual(self.check()[0], 2)
        self.put("Cargo.toml", "[workspace]\nmembers = []\n")
        self.assertIn("has no packages", self.check("fmt")[1])


if __name__ == "__main__":
    unittest.main()
