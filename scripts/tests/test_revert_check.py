"""Does a test guard a fix? The files must come back byte for byte in every case."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from support import GOOD, SCRIPTS, TEST, Folder, needs_cargo, package  # noqa: E402

import cargo_runs as cargo  # noqa: E402
import project_hold as holds  # noqa: E402
import revert_check  # noqa: E402


def undo(old="    a + b\n", new="    a - b\n", file="src/lib.rs"):
    return [{"file": file, "old": old, "new": new}]


@needs_cargo
class Verdicts(Folder):
    def setUp(self):
        super().setUp()
        self.crate("// kept\r\n" + GOOD + TEST)
        self.lib = self.folder / "src/lib.rs"
        self.before = self.lib.read_bytes()

    def verdict(self, wanted, *arguments):
        self.put("undo.json", json.dumps(wanted))
        status, out = self.run_script("revert_check.py", "undo.json", *(arguments or ("--filter", "adds")))
        self.assertEqual(self.lib.read_bytes(), self.before, out)
        self.assertFalse((self.folder / holds.FOLDER).exists(), out)
        return status, out

    def test_a_guarded_fix(self):
        status, out = self.verdict(undo())
        self.assertEqual(status, 0, out)
        self.assertIn("without the fix: failed (tests::adds)", out)
        self.assertIn("with the fix:    passed (1 test)", out)
        self.assertIn("RESULT: the test guards the fix", out)

    def test_an_unguarded_fix(self):
        status, out = self.verdict(undo("// kept\n", ""))
        self.assertEqual(status, 1, out)
        self.assertIn("does NOT guard", out)

    def test_code_that_does_not_compile_is_no_answer(self):
        status, out = self.verdict(undo(new="    a +\n"))
        self.assertEqual(status, 2)
        self.assertIn("does not compile", out)

    def test_a_doctest_that_does_not_compile_is_no_answer(self):
        for edition in ("2021", "2024"):
            self.crate("/// ```\n/// assert_eq!(demo::add(1, 2), 3);\n/// ```\n" + GOOD)
            self.put("Cargo.toml", package("demo").replace("2021", edition))
            self.before = self.lib.read_bytes()
            for more in ([], ["--", "--nocapture"]):
                status, out = self.verdict(undo("pub fn add", "fn add"), "--filter", "add", *more)
                self.assertEqual(status, 2, out)
                self.assertIn("a doctest does not compile", out)
                self.assertIn("private", out)
            status, out = self.verdict(undo(), "--filter", "add")
            self.assertEqual(status, 0, out)

    def test_a_member_outside_the_workspace_folder(self):
        self.put("ws/Cargo.toml", '[workspace]\nmembers = ["one", "../outside"]\nresolver = "2"\n')
        self.put("ws/one/Cargo.toml", package("one"))
        self.put("ws/one/src/lib.rs", GOOD + TEST)
        self.put("outside/Cargo.toml", package("outside", more='workspace = "../ws"\n'))
        self.put("outside/src/lib.rs", GOOD + TEST)
        self.put("undo.json", json.dumps(undo()))

        def check(project):
            return self.run_script("revert_check.py", "undo.json", "--filter", "adds", "--project", project)
        for held, project in (("ws", "outside"), ("outside", "ws/one"), ("outside", "outside/src")):
            hold = holds.Hold(self.folder / held)
            status, out = check(project)
            hold.release()
            self.assertEqual(status, 2, out)
            self.assertIn("is running", out)
        hold = holds.Hold(self.folder / "outside")
        hold.write({"0": "src/lib.rs"})
        hold.handle.close()
        status, out = check("ws/one")
        self.assertEqual(status, 2, out)
        self.assertIn(f"--restore --project {self.folder / 'outside'}", out)
        shutil.rmtree(self.folder / "outside" / holds.FOLDER)
        for project in ("ws/one", "outside"):
            status, out = check(project)
            self.assertEqual(status, 0, out)
            self.assertIn(f"put back: {'one/' * (project != 'outside')}src/lib.rs", out)
        self.assertEqual([p.name for name in ("ws", "outside") for p in (self.folder / name).iterdir() if p.name == holds.FOLDER], [])
        records = []

        def compare(*_):
            records.extend(json.loads((self.folder / name / holds.FOLDER / holds.RECORD).read_text())["project"] for name in ("ws", "outside"))
            return 0
        with mock.patch.object(revert_check, "compare", compare):
            revert_check.check(["undo.json", "--filter", "adds", "--project", str(self.folder / "outside/src")])
        self.assertEqual(records, [".", "src"], "both are held, and the one with the copies knows where the check was started")

    def test_no_test_and_edits_that_do_not_fit(self):
        self.assertIn("no test matched", self.verdict(undo("// kept\n", ""), "--filter", "nosuch")[1])
        status, out = self.verdict(undo("    a * b\n"))
        self.assertEqual(status, 2)
        self.assertIn("nothing was changed", out)

    def test_edits_that_cannot_be_read_or_change_nothing_are_no_answer(self):
        status, out = self.verdict([*undo("a + b", "a - b"), *undo("a - b", "a + b")])
        self.assertEqual(status, 2, out)
        self.assertIn("change nothing", out)
        self.put("undo.json", b"\xff\xfe[")
        status, out = self.run_script("revert_check.py", "undo.json", "--filter", "adds")
        self.assertEqual(status, 2, out)
        self.assertIn("has no answer", out)

    def test_a_test_program_without_totals(self):
        self.put("Cargo.toml", package("demo", more='\n[[test]]\nname = "own"\nharness = false\n'))
        self.put("tests/own.rs", "fn main() {\n    assert_eq!(demo::add(1, 2), 3);\n}\n")
        status, out = self.verdict(undo(), "--test", "own")
        self.assertEqual(status, 0, out)
        self.assertIn("with the fix:    passed\n", out)

    def test_a_runner_that_cannot_start_is_no_answer(self):
        host = cargo.host(self.folder)
        good = f"[target.{host}]\nrunner = {json.dumps([sys.executable, '-c', 'import subprocess, sys; sys.exit(subprocess.call(sys.argv[1:]))'])}\n"
        self.put(".cargo/config.toml", good)
        status, out = self.verdict(undo())
        self.assertEqual(status, 0, out)
        bad = undo(json.dumps(sys.executable), '"no-such-runner"', ".cargo/config.toml")
        for more in (["--lib", "--filter", "adds"], ["--filter", "add"]):
            status, out = self.verdict(bad, *more)
            self.assertEqual(status, 2, out)
            self.assertIn("could not be started", out)
            self.assertIn("no-such-runner", out)
        self.assertEqual((self.folder / ".cargo/config.toml").read_text(), good)

    def test_a_file_outside_the_tested_package_is_no_answer(self):
        self.put("notes.rs", "one\n")
        self.verdict(undo())
        status, out = self.verdict(undo("one", "two", "notes.rs"))
        self.assertEqual(status, 2, out)
        self.assertIn("used an old build", out)
        self.put("inner/Cargo.toml", package("inner", more="\n[workspace]\n"))
        self.put("inner/src/lib.rs", "one\n")
        status, out = self.verdict([*undo(), *undo("one", "two", "inner/src/lib.rs")])
        self.assertEqual(status, 2, out)

    def test_every_changed_package_must_be_compiled(self):
        self.put("Cargo.toml", package("demo", more='\n[workspace]\nmembers = ["inner"]\n'))
        self.put("inner/Cargo.toml", package("inner"))
        self.put("inner/src/lib.rs", "//! one\n")
        status, out = self.verdict([*undo(), *undo("one", "two", "inner/src/lib.rs")], "-p", "demo", "--filter", "adds")
        self.assertEqual(status, 2, out)
        self.assertRegex(out, r"instead of the changed file .*inner.src.lib\.rs")

    def test_the_project_is_held_until_the_second_test_has_ended(self):
        self.put("undo.json", json.dumps(undo()))
        seen, real = [], revert_check.test

        def test(*arguments):
            with self.assertRaisesRegex(holds.Busy, "is running"):
                holds.Hold(self.folder)
            seen.append(self.lib.read_bytes() == self.before)
            return real(*arguments)
        with mock.patch.object(revert_check, "test", test), mock.patch("builtins.print"):
            status = revert_check.check([str(self.folder / "undo.json"), "--filter", "adds", "--project", str(self.folder)])
        self.assertEqual((status, seen), (0, [False, True]))
        holds.Hold(self.folder).release()

    def test_cargo_clean_in_the_middle_loses_nothing(self):
        self.put("undo.json", json.dumps(undo()))

        def test(*_):
            shutil.rmtree(self.folder / "target", ignore_errors=sys.platform == "win32")  # the open lock file stays there
            raise KeyboardInterrupt
        with mock.patch.object(revert_check, "test", test), mock.patch("builtins.print"), self.assertRaises(KeyboardInterrupt):
            revert_check.check([str(self.folder / "undo.json"), "--filter", "adds", "--project", str(self.folder)])
        self.assertEqual(self.lib.read_bytes(), self.before)
        self.assertFalse((self.folder / holds.FOLDER).exists())

    def test_a_check_from_a_member_holds_the_whole_workspace(self):
        self.put("ws/Cargo.toml", '[workspace]\nmembers = ["one"]\nresolver = "2"\n')
        self.put("ws/one/Cargo.toml", package("one"))
        self.put("ws/one/src/lib.rs", GOOD + TEST)
        self.put("undo.json", json.dumps(undo()))
        hold = holds.Hold(self.folder / "ws")
        status, out = self.run_script("revert_check.py", "undo.json", "--filter", "adds", "--project", "ws/one")
        self.assertEqual(status, 2, out)
        self.assertIn("is running", out)
        hold.release()
        status, out = self.run_script("revert_check.py", "--filter", "adds", "undo.json", "--project", "ws/one")
        self.assertEqual(status, 0, out)
        self.assertIn("put back: one/src/lib.rs", out)

    def test_a_broken_manifest_points_to_restore(self):
        hold = holds.Hold(self.folder)
        hold.write({"0": "src/lib.rs"})
        hold.handle.close()
        self.put("Cargo.toml", "[package\n")
        self.put("undo.json", json.dumps(undo()))
        self.assertIn("--restore puts its files back", self.run_script("revert_check.py", "undo.json", "--filter", "adds")[1])

    def test_the_scripts_leave_no_bytecode(self):
        copy = self.folder / "scripts"
        shutil.copytree(SCRIPTS, copy, ignore=shutil.ignore_patterns("__pycache__", "tests"))
        for name in ("revert_check.py", "rust_check.py", "crate_source.py"):
            subprocess.run([sys.executable, str(copy / name), "--help"], capture_output=True, check=True,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        self.assertFalse((copy / "__pycache__").exists())

    def test_a_crash_counts_as_a_failure(self):
        self.crate(GOOD.replace("a + b", "if a == 1 { a + b } else { 0 }") + TEST)
        self.before = self.lib.read_bytes()
        status, out = self.verdict(undo("if a == 1 { a + b } else { 0 }", "std::process::abort()"))
        self.assertEqual(status, 0, out)
        self.assertIn("stopped without a result", out)


if __name__ == "__main__":
    unittest.main()
