"""Exact edits: all of them or none, with the bytes that no edit names left alone."""
import json
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from support import Folder  # noqa: E402

import apply_edits as edits  # noqa: E402


def edit(file, old, new, **more):
    return {"file": file, "old": old, "new": new, **more}


class Apply(Folder):
    def apply(self, *wanted, flags=()):
        self.put("edits.json", json.dumps(wanted))
        return self.run_script("apply_edits.py", "edits.json", *flags)

    def test_several_edits_in_several_files(self):
        a, b = self.put("a.rs", "one\ntwo\ntwo\n"), self.put("sub/b.rs", "three\n")
        status, out = self.apply(edit("a.rs", "one\n", "1\n1b\n"), edit("a.rs", "two", "2", count=2), edit("sub/b.rs", "three", "3"))
        self.assertEqual((status, a.read_bytes(), b.read_bytes()), (0, b"1\n1b\n2\n2\n", b"3\n"))
        self.assertIn("a.rs: lines 1, 3, 4", out)
        self.assertIn("applied: 3 edits in 2 files", out)

    def test_one_misfit_changes_no_file(self):
        a, b = self.put("a.rs", "one\n"), self.put("b.rs", "x\nx\n")
        status, out = self.apply(edit("a.rs", "one", "1"), edit("b.rs", "x", "y"), edit("missing.rs", "x", "y"))
        self.assertEqual((status, a.read_bytes(), b.read_bytes()), (1, b"one\n", b"x\nx\n"))
        self.assertIn("edit 2, b.rs: old text found 2 times instead of 1, on lines 1, 2", out)
        self.assertIn("edit 3, missing.rs: cannot be read", out)
        self.assertIn("2 of 3 edits do not fit", out)

    def test_a_later_edit_sees_the_earlier_one(self):
        a = self.put("a.rs", "fn old() {}\n")
        self.assertEqual(self.apply(edit("a.rs", "old", "middle"), edit("a.rs", "fn middle", "fn new"))[0], 0)
        self.assertEqual(a.read_bytes(), b"fn new() {}\n")

    def test_check_writes_nothing(self):
        a = self.put("a.rs", "one\n")
        status, out = self.apply(edit("a.rs", "one", "1"), flags=["--check"])
        self.assertEqual((status, a.read_bytes()), (0, b"one\n"))
        self.assertIn("fits: 1 edit in 1 file", out)

    def test_edits_from_standard_input(self):
        a = self.put("a.rs", "é one\n")
        text = b"\xef\xbb\xbf" + json.dumps([edit("a.rs", "é one", "ü 1")], ensure_ascii=False).encode()
        self.assertEqual(self.run_script("apply_edits.py", "-", stdin=text)[0], 0)
        self.assertEqual(a.read_bytes().decode(), "ü 1\n")

    def test_line_endings_and_odd_bytes_stay(self):
        windows = self.put("w.rs", b"\xef\xbb\xbfone\r\ntwo\r\n\xff\xfe\r\n")
        mixed = self.put("m.rs", b"a\nb\r\nc\na\nb\n")
        status, out = self.apply(edit("w.rs", "one\ntwo", "1\n2\n3"), edit("w.rs", "3", "3\n4"),
                                 edit("m.rs", "a\nb", "A\nB", count=2))
        self.assertEqual(status, 0, out)
        self.assertEqual(windows.read_bytes(), b"\xef\xbb\xbf1\r\n2\r\n3\r\n4\r\n\xff\xfe\r\n")
        self.assertEqual(mixed.read_bytes(), b"A\nB\r\nc\nA\nB\n")

    def test_an_old_text_that_starts_with_a_newline_stands_once(self):
        a = self.put("a.rs", b"one\r\nfn two() {}\r\n")
        status, out = self.apply(edit("a.rs", "\nfn two", "\n\nfn three"))
        self.assertEqual((status, a.read_bytes()), (0, b"one\r\n\r\nfn three() {}\r\n"), out)

    def test_the_closest_place_is_named(self):
        self.put("a.rs", "fn a() {\n    x();\n}\n\nfn b() {\n    y(1);\n}\n")
        out = self.apply(edit("a.rs", "fn b() {\n    y(2);\n}\n", ""))[1]
        self.assertIn("starts at line 5 and differs at line 6", out)
        self.assertIn("file: '    y(1);'", out)
        self.assertIn("differs only in its spaces at line 2", self.apply(edit("a.rs", "fn a() {\n  x();", ""))[1])
        self.assertIn("no line is close to its first line", self.apply(edit("a.rs", "struct Nothing;", ""))[1])

    def test_refused_input(self):
        self.put("a.rs", "one\n")
        for bad, said in ((edit("../a.rs", "one", "1"), "is outside"), (edit("a.rs", "", "1"), 'empty "old"'),
                          (edit("a.rs", "one", "1", cuont=2), "unknown field: cuont"), ({"file": "a.rs"}, "needs"),
                          (edit("a.rs", "one", "1", count=0), "at least 1"), (edit("a.rs", "one", "1", count=True), "at least 1")):
            status, out = self.apply(bad)
            self.assertEqual(status, 2, out)
            self.assertIn(said, out)
        self.assertEqual(self.apply()[0], 2)
        self.put("edits.json", "[{")
        self.assertIn("not valid JSON", self.run_script("apply_edits.py", "edits.json")[1])
        status, out = self.apply(edit("a.rs", "one", "\ud800"))
        self.assertEqual(status, 2, out)
        self.assertIn("half a character", out)
        self.assertIn("old and new are the same", self.apply(edit("a.rs", "one", "one"))[1])

    def test_a_failure_while_writing_puts_everything_back(self):
        a, b = self.put("a.rs", "one\n"), self.put("b.rs", "two\n")
        changes, problems = edits.plan([edit("a.rs", "one", "1"), edit("b.rs", "two", "2")], self.folder)
        self.assertEqual(problems, [])
        real, calls = os.replace, []

        def second_fails(source, target):
            calls.append(target)
            if len(calls) == 2:
                raise PermissionError("in use")
            real(source, target)
        with mock.patch.object(edits.os, "replace", second_fails), self.assertRaises(PermissionError):
            edits.write(changes)
        self.assertEqual((a.read_bytes(), b.read_bytes()), (b"one\n", b"two\n"))
        self.assertEqual(sorted(p.name for p in self.folder.iterdir()), ["a.rs", "b.rs"])

    def test_a_file_changed_in_the_meantime_is_left_alone(self):
        a = self.put("a.rs", "one\n")
        changes, _ = edits.plan([edit("a.rs", "one", "1")], self.folder)
        a.write_bytes(b"one more\n")
        with self.assertRaises(OSError):
            edits.write(changes)
        self.assertEqual(a.read_bytes(), b"one more\n")

    @unittest.skipIf(os.name == "nt", "Windows has no executable bit")
    def test_the_executable_bit_stays(self):
        a = self.put("a.sh", "one\n")
        a.chmod(0o755)
        self.assertEqual(self.apply(edit("a.sh", "one", "1"))[0], 0)
        self.assertEqual(a.stat().st_mode & 0o777, 0o755)


if __name__ == "__main__":
    unittest.main()
