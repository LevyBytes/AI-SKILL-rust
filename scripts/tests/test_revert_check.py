"""Does a test guard a fix? The files must come back byte for byte in every case."""
import json
import os
import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from support import GOOD, TEST, Folder, needs_cargo, package  # noqa: E402

import apply_edits as edits  # noqa: E402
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
        self.assertFalse(revert_check.saved_folder(self.folder / "target").exists(), out)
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

    def test_a_file_outside_the_tested_package_is_no_answer(self):
        self.put("notes.rs", "one\n")
        self.verdict(undo())
        status, out = self.verdict(undo("one", "two", "notes.rs"))
        self.assertEqual(status, 2, out)
        self.assertIn("used an old build", out)

    def test_a_crash_counts_as_a_failure(self):
        self.crate(GOOD.replace("a + b", "if a == 1 { a + b } else { 0 }") + TEST)
        self.before = self.lib.read_bytes()
        status, out = self.verdict(undo("if a == 1 { a + b } else { 0 }", "std::process::abort()"))
        self.assertEqual(status, 0, out)
        self.assertIn("stopped without a result", out)


class Restore(Folder):
    def start(self):
        path = self.put("a.rs", "fixed\n")
        changes, _ = edits.plan([{"file": "a.rs", "old": "fixed", "new": "undone"}], self.folder)
        folder = revert_check.saved_folder(self.folder / "target")
        revert_check.save(folder, changes)
        edits.write(changes)
        return path, folder, changes

    def test_a_cut_off_run_is_put_back(self):
        path, folder, changes = self.start()
        with self.assertRaises(revert_check.cargo.Refusal):
            revert_check.save(folder, changes)
        self.assertEqual(revert_check.restore(folder), [])
        self.assertEqual(path.read_bytes(), b"fixed\n")
        self.assertFalse(folder.exists())

    def test_a_file_someone_changed_is_left_alone(self):
        path, folder, _ = self.start()
        path.write_bytes(b"new work\n")
        self.assertIn("was changed during the check", revert_check.restore(folder)[0])
        self.assertEqual(path.read_bytes(), b"new work\n")
        self.assertEqual((folder / "0.fixed").read_bytes(), b"fixed\n")

    def test_a_slow_clock_is_waited_for(self):
        path, folder, _ = self.start()
        late = time.time() - 0.3
        os.utime(path, (late, late))
        self.assertIsNone(revert_check.make_newer([path], folder))
        self.assertGreater(path.stat().st_mtime_ns, (folder / "clock").stat().st_mtime_ns)
        self.assertEqual(path.read_bytes(), b"undone\n")
        os.utime(path, (late - 500, late - 500))
        self.assertIn("behind", revert_check.make_newer([path], folder))


if __name__ == "__main__":
    unittest.main()
