"""Holding a project: one check at a time, and every file back whatever happens in between. No cargo needed."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import support  # noqa: E402

import apply_edits as edits  # noqa: E402
import project_hold as holds  # noqa: E402
import revert_check  # noqa: E402

HOLDER = """import sys, time
sys.path.insert(0, sys.argv[1])
import project_hold, pathlib
hold = project_hold.Hold(pathlib.Path(sys.argv[2]))
print("held", flush=True)
time.sleep(60)
"""


class Holding(support.Folder):
    def setUp(self):
        super().setUp()
        self.root = self.folder / "project"
        self.path = self.put("project/src/a.rs", "fixed\n")
        self.inner = self.root / holds.FOLDER

    def undo(self, *names):
        """Hold the project and take the fix out, as a check does."""
        hold = holds.Hold(self.root)
        self.addCleanup(hold.handle.close)
        wanted = [{"file": n, "old": "fixed", "new": "undone"} for n in names or ["src/a.rs"]]
        hold.changes = edits.plan(wanted, self.root)[0]
        hold.save(self.root, hold.changes)
        edits.write(hold.changes)
        return hold

    def cut_off(self, *names):
        self.undo(*names).handle.close()

    def restore(self, *more):
        return self.run_script("revert_check.py", "--restore", "--project", "project", *more)

    def test_the_files_come_back_and_nothing_stays(self):
        hold = self.undo()
        self.assertEqual(self.path.read_bytes(), b"undone\n")
        self.assertEqual(hold.put_back(), ([self.path], []))
        self.assertTrue(self.inner.is_dir())
        hold.release()
        self.assertEqual(self.path.read_bytes(), b"fixed\n")
        self.assertEqual([p.name for p in self.root.iterdir()], ["src"])

    def test_a_cut_off_check_is_put_back_without_cargo(self):
        self.put("project/Cargo.toml", 'name = "fixed"\n')
        self.cut_off("src/a.rs", "Cargo.toml")
        self.put("project/Cargo.toml", 'name = "undone"\n')
        shutil.rmtree(self.root / "target", ignore_errors=True)
        status, out = self.run_script("revert_check.py", "--restore", "--project", "project", env={"PATH": ""})
        self.assertEqual(status, 0, out)
        self.assertIn("put back: src/a.rs, Cargo.toml", out)
        self.assertEqual((self.path.read_bytes(), (self.root / "Cargo.toml").read_bytes()), (b"fixed\n", b'name = "fixed"\n'))
        self.assertFalse(self.inner.exists())
        self.assertIn("nothing to put back", self.restore()[1])

    def test_a_new_check_waits_for_the_restore(self):
        self.put("project/Cargo.toml", support.package("demo"))
        self.put("project/src/lib.rs", "\n")
        self.put("undo.json", "[]")
        self.cut_off()
        if shutil.which("cargo"):
            status, out = self.run_script("revert_check.py", "undo.json", "--filter", "x", "--project", "project")
            self.assertEqual(status, 2)
            self.assertIn("--restore --project", out)
        self.assertEqual(self.path.read_bytes(), b"undone\n")
        self.assertEqual(self.restore()[0], 0)

    def test_a_running_check_keeps_others_and_restore_away(self):
        self.cut_off()
        process = subprocess.Popen([sys.executable, "-B", "-c", HOLDER, str(support.SCRIPTS), str(self.root)], stdout=subprocess.PIPE,
                                   creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        self.addCleanup(process.stdout.close)
        self.addCleanup(process.wait)
        self.addCleanup(process.kill)
        self.assertEqual(process.stdout.readline().strip(), b"held")
        with self.assertRaisesRegex(holds.Busy, "is running"):
            holds.Hold(self.root)
        status, out = self.restore()
        self.assertEqual((status, self.path.read_bytes()), (2, b"undone\n"), out)
        self.assertIn("is running", out)
        process.kill()
        process.wait()
        self.assertEqual((self.restore()[0], self.path.read_bytes()), (0, b"fixed\n"))

    def test_only_one_of_many_gets_the_project(self):
        code = HOLDER.replace("time.sleep(60)", "time.sleep(0.02); hold.release()")
        many = [subprocess.Popen([sys.executable, "-B", "-c", code, str(support.SCRIPTS), str(self.root)], stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)) for _ in range(12)]
        ended = [(*p.communicate(timeout=60), p.returncode) for p in many]
        self.assertGreaterEqual(sum(code == 0 for *_, code in ended), 1)
        for _, error, code in ended:
            self.assertTrue(code == 0 or b"is running" in error or b"keeps changing" in error, error.decode())
        self.assertEqual([p.name for p in self.root.iterdir()], ["src"])

    def test_a_changed_file_is_kept_with_its_old_text_and_blocks_nothing(self):
        self.put("project/src/b.rs", "fixed\n")
        hold = self.undo("src/a.rs", "src/b.rs")
        self.path.write_bytes(b"new work\n")
        good, problems = hold.put_back()
        hold.release()
        self.assertEqual((self.path.read_bytes(), [p.name for p in good]), (b"new work\n", ["b.rs"]))
        kept = next(self.inner.glob("kept-*/src/a.rs"))
        self.assertEqual(kept.read_bytes(), b"fixed\n")
        self.assertIn(str(kept), problems[0])
        self.assertEqual((self.inner / ".gitignore").read_text(), "*\n")
        again = holds.Hold(self.root)
        self.assertIsNone(again.record)
        again.release()
        self.assertTrue(kept.exists())

    def test_a_file_that_cannot_be_written_waits(self):
        self.put("project/src/b.rs", "fixed\n")
        hold = self.undo("src/a.rs", "src/b.rs")
        real = edits.write

        def write(changes):
            if changes[0].path == self.path:
                raise PermissionError("in use")
            real(changes)
        with mock.patch.object(edits, "write", write):
            good, problems = hold.put_back()
        hold.release()
        self.assertEqual(([p.name for p in good], len(problems)), (["b.rs"], 1))
        self.assertEqual((self.restore()[0], self.path.read_bytes()), (0, b"fixed\n"))

    def test_a_missing_file_comes_back(self):
        hold = self.undo()
        self.path.unlink()
        self.assertEqual(hold.put_back(), ([self.path], []))
        self.assertEqual(self.path.read_bytes(), b"fixed\n")
        hold.release()

    def test_a_record_cannot_reach_outside_the_project(self):
        outside = self.put("outside.txt", "undone\n")
        self.cut_off()
        record = json.loads((self.inner / holds.RECORD).read_text())
        for name in ("../outside.txt", str(outside), "."):
            (self.inner / holds.RECORD).write_text(json.dumps({**record, "files": {"0": name}}))
            status, out = self.restore()
            self.assertEqual((status, outside.read_bytes()), (2, b"undone\n"), out)
            self.assertIn("nothing was put back", out)
        for bad in ("[", "[]", "{}", json.dumps({**record, "files": {"../x": "a"}}), json.dumps({**record, "files": ["a"]})):
            (self.inner / holds.RECORD).write_text(bad)
            status, out = self.restore()
            self.assertEqual(status, 2, out)
            self.assertIn("cannot be read", out)

    def test_a_link_is_not_followed(self):
        outside = self.put("outside.txt", "undone\n")
        self.cut_off()
        self.path.unlink()
        try:
            os.symlink(outside, self.path)
        except OSError:
            self.skipTest("this account cannot make links")
        self.assertEqual((self.restore()[0], outside.read_bytes()), (2, b"undone\n"))
        self.path.unlink()
        self.assertEqual(self.restore()[0], 0)
        os.symlink(self.folder, self.inner, target_is_directory=True)
        with self.assertRaisesRegex(holds.Busy, "is a link"):
            holds.Hold(self.root)

    def test_links_in_the_folder_are_not_followed(self):
        outside = self.put("outside.txt", "mine\n")
        self.inner.mkdir()
        names = [".gitignore", "0.fixed", "0.undone", "run.new"]
        try:
            for name in names:
                os.symlink(outside, self.inner / name)
        except OSError:
            self.skipTest("this account cannot make links")
        hold = self.undo()
        self.assertEqual(((self.inner / "0.fixed").read_bytes(), (self.inner / ".gitignore").read_bytes()), (b"fixed\n", b"*\n"))
        self.assertEqual(hold.put_back(), ([self.path], []))
        hold.release()
        self.assertEqual((self.path.read_bytes(), outside.read_bytes()), (b"fixed\n", b"mine\n"))
        self.inner.mkdir(exist_ok=True)
        gone = self.folder / "gone.txt"
        for name in ("lock", holds.RECORD):
            os.symlink(gone, self.inner / name)
            with self.assertRaisesRegex(holds.Busy, "is a link"):
                holds.Hold(self.root)
            (self.inner / name).unlink()
        self.assertFalse(gone.exists())

    def test_a_file_that_comes_back_at_the_last_moment_is_kept(self):
        hold = self.undo()
        self.path.unlink()
        real = edits.give_name

        def give_name(file, path):
            if path == self.path:
                path.write_bytes(b"new work\n")
            real(file, path)
        with mock.patch.object(edits, "give_name", give_name):
            good, problems = hold.put_back()
        hold.release()
        self.assertEqual((self.path.read_bytes(), good), (b"new work\n", []))
        kept = next(self.inner.glob("kept-*/src/a.rs"))
        self.assertEqual(kept.read_bytes(), b"fixed\n")
        self.assertIn(str(kept), problems[0])
        self.assertEqual([p.name for p in self.path.parent.iterdir()], ["a.rs"])

    def test_two_systems_at_the_same_time(self):
        """Windows and WSL do not see each other's locks, so both can get this far. Only one may go on."""
        with mock.patch.object(holds, "lock"):
            first, second, third = (holds.Hold(self.root) for _ in range(3))
        changes = edits.plan([{"file": "src/a.rs", "old": "fixed", "new": "undone"}], self.root)[0]
        first.save(self.root, changes)
        edits.write(changes)
        with mock.patch.object(holds, "this_system", return_value="WSL Other on there"), self.assertRaisesRegex(holds.Busy, "just started"):
            second.save(self.root, changes)
        second.release()
        third.release()  # one whose edits did not fit never saves anything
        self.assertTrue((self.inner / "lock").exists())
        self.assertEqual(first.put_back(), ([self.path], []))
        first.release()
        self.assertEqual(self.path.read_bytes(), b"fixed\n")
        self.assertEqual([p.name for p in self.root.iterdir()], ["src"])

    def test_another_system_is_named(self):
        self.cut_off()
        with mock.patch.object(holds, "this_system", return_value="WSL Other on there"), self.assertRaises(holds.Busy) as caught:
            holds.Hold(self.root)
        self.assertIn(holds.this_system(), str(caught.exception))
        self.assertEqual(self.restore()[0], 0)

    def test_restore_is_for_the_project_that_was_named(self):
        self.put("project/part/x.rs", "\n")
        self.cut_off()
        status, out = self.run_script("revert_check.py", "--restore", "--project", "project/part")
        self.assertEqual((status, self.path.read_bytes()), (2, b"undone\n"))
        self.assertIn(f"add --project {self.root}", out)

    def test_files_of_others_in_the_folder_stay(self):
        mine = self.put(f"project/{holds.FOLDER}/notes.txt", "mine\n")
        hold = self.undo()
        hold.put_back()
        hold.release()
        self.assertEqual(mine.read_bytes(), b"mine\n")

    def test_a_slow_clock_is_waited_for(self):
        late = time.time() - 0.3
        os.utime(self.path, (late, late))
        self.assertIsNone(revert_check.make_newer([self.path], self.folder))
        self.assertGreater(self.path.stat().st_mtime, late + 0.3)
        self.assertEqual(self.path.read_bytes(), b"fixed\n")
        os.utime(self.path, (late - 500, late - 500))
        self.assertIn("behind", revert_check.make_newer([self.path], self.folder))
        self.assertIn("could not be made newer", revert_check.make_newer([self.path], Path(tempfile.gettempdir()) / "no such folder"))


if __name__ == "__main__":
    unittest.main()
