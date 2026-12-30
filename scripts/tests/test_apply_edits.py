"""Exact edits: all of them or none, with the bytes that no edit names left alone."""
import json
import os
import random
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from support import Folder  # noqa: E402

import apply_edits as edits  # noqa: E402

ROOT = hasattr(os, "geteuid") and os.geteuid() == 0


def can_rename_new():
    """Whether this system has the step that rename_new() needs. Windows does without it."""
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "a").touch()
        return os.name != "nt" and edits.rename_new(Path(folder, "a"), Path(folder, "b"))


needs_rename_new = unittest.skipUnless(can_rename_new(), "this system cannot rename without the risk of overwriting, or needs no such step")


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

    def test_line_numbers_are_those_of_the_finished_file(self):
        self.put("a.rs", "head\nmiddle\ntail\n")
        out = self.apply(edit("a.rs", "tail", "TAIL"), edit("a.rs", "head", "head\nextra"))[1]
        self.assertIn("a.rs: lines 1, 4\n", out)
        self.put("a.rs", "one\ntwo\nthree\n")
        out = self.apply(edit("a.rs", "two", "2"), edit("a.rs", "one\n2\nthree", "all"))[1]
        self.assertIn("a.rs: line 1\n", out)

    def test_a_misfit_after_other_edits_says_how_lines_are_counted(self):
        self.put("a.rs", "one\nx\nx\n")
        out = self.apply(edit("a.rs", "one", "1\n1b"), edit("a.rs", "x", "y"))[1]
        self.assertIn("edit 2, a.rs (lines counted after the edits before it): old text found 2 times instead of 1, on lines 3, 4", out)
        self.assertIn("edit 1, a.rs: old text found", self.apply(edit("a.rs", "x", "y"))[1])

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

    def test_the_search_for_the_closest_place(self):
        def slowly(want, have):
            return [next(n for n in range(len(want) + 1) if want[n:n + 1] != have[at + n:at + n + 1] or n == len(want))
                    for at in range(len(have))]
        dice = random.Random(1)
        for _ in range(400):
            want, have = ([dice.choice("ab") for _ in range(dice.randint(1, most))] for most in (5, 14))
            self.assertEqual(edits.equal_lines(want, have), slowly(want, have), (want, have))
        began = time.monotonic()
        said = edits.misfit("same\n" * 60000, "same\n" * 30000 + "other\n", [], 1)
        self.assertLess(time.monotonic() - began, 10)
        self.assertIn("starts at line 1 and differs at line 30001", said)

    def test_refused_input(self):
        self.put("a.rs", "one\n")
        for bad, said in ((edit("a\0.rs", "one", "1"), "edit 1 has a file name with a NUL character"), (edit("../a.rs", "one", "1"), "is outside"), (edit("a.rs", "", "1"), 'empty "old"'),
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
        with self.second_file_fails(), self.assertRaises(PermissionError):
            edits.write(changes)
        self.assertEqual((a.read_bytes(), b.read_bytes()), (b"one\n", b"two\n"))
        self.assertEqual(self.names(), ["a.rs", "b.rs"])

    def names(self):
        return sorted(p.name for p in self.folder.iterdir())

    def second_file_fails(self, first=lambda: None):
        """An error when b.rs is to be written, and what happens just before it."""
        real = edits.exchange

        def exchange(path, expected, new):
            if path.name == "b.rs":
                first()
                raise PermissionError("in use")
            return real(path, expected, new)
        return mock.patch.object(edits, "exchange", exchange)

    def two_changes(self):
        self.put("a.rs", "one\n"), self.put("b.rs", "two\n")
        return edits.plan([edit("a.rs", "one", "1"), edit("b.rs", "two", "2")], self.folder)[0]

    def test_putting_back_needs_no_write_access_to_the_file(self):
        changes, a = self.two_changes(), self.folder / "a.rs"
        self.addCleanup(lambda: a.chmod(0o666))
        with self.second_file_fails(lambda: a.chmod(0o444)), self.assertRaises(PermissionError):
            edits.write(changes)
        self.assertEqual(a.read_bytes(), b"one\n")

    @unittest.skipIf(os.name == "nt" or ROOT, "this account can look into every folder")
    def test_a_folder_that_closes_halfway_is_no_clean_end(self):
        self.put("one/a.rs", "one\n"), self.put("b.rs", "two\n")
        changes = edits.plan([edit("one/a.rs", "one", "1"), edit("b.rs", "two", "2")], self.folder)[0]
        folder = self.folder / "one"
        self.addCleanup(folder.chmod, 0o700)
        with self.second_file_fails(lambda: folder.chmod(0)), self.assertRaises(edits.Unfinished) as caught:
            edits.write(changes)
        folder.chmod(0o700)
        kept = next(p for p in folder.iterdir() if p.name.endswith(edits.NEW + edits.OLD))
        self.assertEqual(((folder / "a.rs").read_bytes(), kept.read_bytes()), (b"1\n", b"one\n"))
        self.assertIn(str(kept), str(caught.exception))
        self.assertNotIn("b.rs", str(caught.exception))

    def test_a_link_that_leads_to_itself(self):
        self.put("a.rs", "one\n")
        try:
            os.symlink("loop.rs", self.folder / "loop.rs")
        except OSError:
            self.skipTest("this account cannot make links")
        status, out = self.apply(edit("a.rs", "one", "1"), edit("loop.rs", "x", "y"))
        self.assertEqual((status, (self.folder / "a.rs").read_bytes()), (1, b"one\n"), out)
        self.assertIn("edit 2, loop.rs: cannot be read", out)
        for script, *arguments in (("apply_edits.py", "edits.json", "--root", "loop.rs"), ("rust_check.py", "fmt", "--project", "loop.rs"),
                                   ("revert_check.py", "edits.json", "--filter", "x", "--project", "loop.rs"),
                                   ("crate_source.py", "demo", "--project", "loop.rs")):
            status, out = self.run_script(script, *arguments)
            self.assertNotIn("Traceback", out)
            self.assertEqual(status, 1 if script == "apply_edits.py" and "cannot be read" in out else 2, out)

    def test_putting_back_leaves_newer_work_alone(self):
        changes, a = self.two_changes(), self.folder / "a.rs"
        with self.second_file_fails(lambda: a.write_bytes(b"newer work\n")), self.assertRaises(edits.Unfinished) as caught:
            edits.write(changes)
        self.assertEqual(a.read_bytes(), b"newer work\n")
        kept = next(p for p in self.folder.iterdir() if p.name.endswith(edits.OLD))
        self.assertEqual(kept.read_bytes(), b"one\n")
        self.assertIn(str(kept), str(caught.exception))
        self.assertEqual(len(self.names()), 3)

    def test_work_saved_at_the_last_moment_is_not_overwritten(self):
        changes, a = self.two_changes(), self.folder / "a.rs"
        real = os.rename

        def rename(source, target):
            if Path(source) == a:
                a.write_bytes(b"last moment\n")
            real(source, target)
        with mock.patch.object(edits.os, "rename", rename), self.assertRaisesRegex(OSError, "changed in the meantime"):
            edits.write(changes)
        self.assertEqual((a.read_bytes(), self.names()), (b"last moment\n", ["a.rs", "b.rs"]))

    @unittest.skipIf(os.name == "nt", "Windows moves no file that another program has open for writing")
    def test_work_that_goes_into_the_old_file_after_it_has_moved(self):
        changes, a, real = self.two_changes(), self.folder / "a.rs", edits.exchange
        with open(a, "r+b") as still_open:
            def exchange(path, expected, new):
                real(path, expected, new)
                if path.name == "b.rs" and expected == b"two\n":
                    still_open.write(b"late\n")
                    still_open.flush()
            with mock.patch.object(edits, "exchange", exchange), self.assertRaisesRegex(OSError, "a.rs changed in the meantime"):
                edits.write(changes)
        self.assertEqual((a.read_bytes(), (self.folder / "b.rs").read_bytes(), self.names()), (b"late\n", b"two\n", ["a.rs", "b.rs"]))

    def test_a_file_that_appears_again_is_not_overwritten(self):
        changes, a = self.two_changes(), self.folder / "a.rs"
        real = edits.give_name

        def give_name(file, path):
            if path == a and not a.exists():
                a.write_bytes(b"new file\n")
            real(file, path)
        with mock.patch.object(edits, "give_name", give_name), self.assertRaises(edits.Unfinished) as caught:
            edits.write(changes)
        self.assertEqual(a.read_bytes(), b"new file\n")
        kept = next(p for p in self.folder.iterdir() if p.name.endswith(edits.NEW + edits.OLD))
        self.assertEqual(kept.read_bytes(), b"one\n")
        self.assertIn(str(kept), str(caught.exception))

    def test_a_half_finished_write_has_a_status_of_its_own(self):
        self.put("a.rs", "one\n")
        self.put("edits.json", json.dumps([edit("a.rs", "one", "1")]))
        for error, status in ((edits.Unfinished("x"), 3), (OSError("x"), 2)):
            argv = ["apply_edits.py", str(self.folder / "edits.json"), "--root", str(self.folder)]
            with mock.patch.object(edits, "write", side_effect=error), mock.patch.object(sys, "argv", argv), \
                    mock.patch.object(sys, "stderr"), mock.patch.object(sys, "stdout"):
                self.assertEqual(edits.main(), status)

    def test_an_interruption_right_after_a_file_was_written(self):
        changes, real = self.two_changes(), edits.exchange

        def exchange(path, expected, new):
            real(path, expected, new)
            if path.name == "a.rs" and expected == b"one\n":
                raise KeyboardInterrupt
        with mock.patch.object(edits, "exchange", exchange), self.assertRaises(KeyboardInterrupt):
            edits.write(changes)
        self.assertEqual(((self.folder / "a.rs").read_bytes(), self.names()), (b"one\n", ["a.rs", "b.rs"]))

    def test_an_old_file_that_cannot_be_deleted_is_named(self):
        changes, real = self.two_changes(), os.unlink

        def unlink(name, *more, **options):
            if str(name).endswith(edits.OLD):
                raise OSError("busy")
            real(name, *more, **options)
        with mock.patch.object(edits.os, "unlink", unlink):
            left = edits.write(changes)
        self.assertEqual([Path(name).read_bytes() for name in left], [b"one\n", b"two\n"])
        self.assertEqual((self.folder / "b.rs").read_bytes(), b"2\n")

    @unittest.skipUnless(os.name == "nt", "only Windows keeps a file that is open from being renamed")
    def test_a_file_that_is_held_for_a_moment(self):
        changes, a = self.two_changes(), self.folder / "a.rs"
        held = open(a, "rb")
        timer = threading.Timer(0.3, held.close)
        timer.start()
        self.addCleanup(timer.join)
        edits.write(changes)
        self.assertEqual(a.read_bytes(), b"1\n")

    def test_wsl_waits_too_for_a_file_that_a_windows_program_has_open(self):
        for name, distribution, tries in (("nt", None, 3), ("posix", "Ubuntu", 3), ("posix", None, 1)):
            asked = []

            def action():
                asked.append(None)
                if len(asked) < 3:
                    raise PermissionError(13, "Permission denied")
            given = {k: v for k, v in os.environ.items() if k != "WSL_DISTRO_NAME"} | ({"WSL_DISTRO_NAME": distribution} if distribution else {})
            with mock.patch.object(edits.os, "name", name), mock.patch.dict(os.environ, given, clear=True), mock.patch.object(edits.time, "sleep"):
                try:
                    edits.patiently(action)
                except PermissionError:
                    pass
            self.assertEqual(len(asked), tries, (name, distribution))

    @unittest.skipUnless(ROOT, "only root can give files away")
    def test_the_owner_stays(self):
        a = self.put("a.rs", "one\n")
        os.chown(a, 1234, 2345)
        self.assertEqual(self.apply(edit("a.rs", "one", "1"))[0], 0)
        self.assertEqual((a.stat().st_uid, a.stat().st_gid), (1234, 2345))

    @needs_rename_new
    def test_a_file_system_without_hard_links(self):
        changes = self.two_changes()
        with mock.patch.object(edits.os, "link", side_effect=PermissionError("not supported")):
            edits.write(changes)
            self.assertEqual((self.folder / "a.rs").read_bytes(), b"1\n")
            with self.assertRaises(FileExistsError):
                edits.give_name(self.folder / "a.rs", self.folder / "b.rs")
        self.assertEqual(self.names(), ["a.rs", "b.rs"])

    @needs_rename_new
    def test_without_hard_links_a_file_that_appears_late_stays(self):
        self.put("a.rs", "planned\n")

        def link(file, path):
            self.put("b.rs", "new work\n")
            raise PermissionError("not supported")
        with mock.patch.object(edits.os, "link", link), mock.patch.object(edits.os.path, "lexists", return_value=False):
            with self.assertRaises(FileExistsError):
                edits.give_name(self.folder / "a.rs", self.folder / "b.rs")
        self.assertEqual([(self.folder / n).read_bytes() for n in ("a.rs", "b.rs")], [b"planned\n", b"new work\n"])

    @needs_rename_new
    def test_without_hard_links_the_name_gets_a_finished_file(self):
        self.put("a.rs", "planned\n")
        opened, real = [], open
        with mock.patch.object(edits.os, "link", side_effect=PermissionError("not supported")), \
                mock.patch("builtins.open", lambda name, *more, **options: opened.append(Path(name).name) or real(name, *more, **options)):
            edits.give_name(self.folder / "a.rs", self.folder / "b.rs")
        self.assertNotIn("b.rs", opened, "a file that is written under its name can overwrite what someone saves at that moment")
        self.assertEqual((self.names(), (self.folder / "b.rs").read_bytes()), (["b.rs"], b"planned\n"))

    @unittest.skipIf(os.name == "nt", "Windows renames without hard links")
    def test_where_no_safe_rename_exists_no_file_moves(self):
        changes, moved, real = self.two_changes(), [], os.rename
        with mock.patch.object(edits.os, "link", side_effect=PermissionError(1, "Operation not permitted")), \
                mock.patch.object(edits, "rename_new", return_value=False), \
                mock.patch.object(edits.os, "rename", lambda *names: moved.append(names) or real(*names)), \
                self.assertRaisesRegex(OSError, "Operation not permitted; .* without the risk of overwriting"):
            edits.write(changes)
        self.assertEqual((moved, self.names(), (self.folder / "a.rs").read_bytes()), ([], ["a.rs", "b.rs"], b"one\n"))

    @unittest.skipIf(os.name == "nt", "Windows has no such access rights")
    def test_a_private_file_is_never_readable_for_others(self):
        self.addCleanup(os.umask, os.umask(0))
        (changes, a), seen, real = (self.two_changes(), self.folder / "a.rs"), [], edits.keep_access
        a.chmod(0o600)

        def keep_access(path, new):
            seen.append((os.stat(new).st_mode & 0o777, os.stat(new).st_size > 0))
            real(path, new)
        with mock.patch.object(edits, "keep_access", keep_access):
            edits.write(changes)
            edits.create(self.folder / "c.rs", b"three\n", a)
        self.assertEqual(seen, [(0o600, True)] * 3)
        self.assertEqual([(self.folder / n).stat().st_mode & 0o777 for n in ("a.rs", "b.rs", "c.rs")], [0o600, 0o666, 0o600])

    def test_a_new_file_never_replaces_one(self):
        path = self.folder / "a.rs"
        edits.create(path, b"one\n")
        with self.assertRaises(FileExistsError):
            edits.create(path, b"two\n")
        self.assertEqual((path.read_bytes(), self.names()), (b"one\n", ["a.rs"]))
        with self.assertRaises(FileNotFoundError):
            edits.create(self.folder / "gone/b.rs", b"")

    def test_places_with_either_line_ending(self):
        for text, old, found in (("a\r\nb\r\na\nb", "a\nb", ["a\r\nb", "a\nb"]), ("x\r\ny", "\ny", ["\r\ny"]), ("x\r\ny", "x\n", ["x\r\n"]),
                                 ("x\r\ny", "x", ["x"]), ("aaaa", "aa", ["aa", "aa"]), ("a\rb\r\nc", "b\r\nc", ["b\r\nc"]), ("\r\n\r\n", "\n", ["\r\n"] * 2),
                                 ("a", "ab", [])):
            self.assertEqual([text[start:end] for start, end in edits.places(text, old)], found, (text, old))

    def test_a_long_repetition_is_searched_in_little_time(self):
        began = time.monotonic()
        self.assertEqual(edits.places("same\r\n" * 60000, "same\n" * 30000 + "other\n"), [])
        self.assertLess(time.monotonic() - began, 3)

    @unittest.skipIf(ROOT, "root can write every file")
    def test_a_read_only_file_is_refused(self):
        a = self.put("a.rs", "one\n")
        a.chmod(0o444)
        self.addCleanup(lambda: a.chmod(0o666))
        status, out = self.apply(edit("a.rs", "one", "1"))
        self.assertEqual((status, a.read_bytes()), (1, b"one\n"))
        self.assertIn("edit 1, a.rs: the file is read-only", out)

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
