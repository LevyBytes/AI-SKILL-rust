"""Holding a project: one check at a time, and every file back whatever happens in between. No cargo needed."""
import errno
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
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
        short = mock.patch.object(holds, "SHOWN", 0)
        short.start()
        self.addCleanup(short.stop)

    def undo(self, *names):
        """Hold the project and take the fix out, as a check does."""
        hold = holds.Hold(self.root)
        self.addCleanup(hold.handle.close)
        wanted = [{"file": n, "old": "fixed", "new": "undone"} for n in names or ["src/a.rs"]]
        hold.changes = edits.plan(wanted, self.root)[0]
        hold.save(hold.changes)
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

    def test_a_stop_while_the_files_that_are_back_get_a_newer_time(self):
        other = self.put("project/src/b.rs", "fixed\n")
        hold = self.undo("src/a.rs", "src/b.rs")
        other.write_bytes(b"new work\n")

        def make_newer(paths, _):
            self.assertEqual(paths, [self.path])
            self.path.unlink()  # it moves aside for a moment
            raise KeyboardInterrupt
        with mock.patch.object(revert_check, "make_newer", make_newer), mock.patch("builtins.print"), self.assertRaises(KeyboardInterrupt):
            revert_check.put_back(hold, self.folder)
        hold.handle.close()
        self.assertEqual(json.loads((self.inner / holds.RECORD).read_text())["files"], {"0": "src/a.rs"})
        status, out = self.restore()
        self.assertEqual((status, self.path.read_bytes(), other.read_bytes()), (0, b"fixed\n", b"new work\n"), out)
        self.assertEqual(len([p for p in self.inner.rglob("b.rs")]), 1, "the text from before the check is kept once")

    def test_a_newer_time_that_ends_halfway(self):
        hold, real = self.undo(), edits.write

        def write(changes):
            if changes[0].before != changes[0].after:
                return real(changes)
            self.path.unlink()
            raise edits.Unfinished("a.rs was not put back")
        with mock.patch.object(edits, "write", write), mock.patch("builtins.print"), self.assertRaises(edits.Unfinished):
            revert_check.put_back(hold, self.folder)
        hold.release()
        status, out = self.restore()
        self.assertEqual((status, self.path.read_bytes()), (0, b"fixed\n"), out)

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
        self.assertEqual(sorted(p.name for p in self.inner.iterdir()), [".gitignore", kept.relative_to(self.inner).parts[0], "lock"],
                         "the folder stays, and its lock with it; a record would keep another system out")
        again = holds.Hold(self.root)
        self.assertEqual(again.record["files"], {})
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
        named = []
        with mock.patch.object(edits, "write", write):
            good, problems = hold.put_back(lambda files: named.append((files, hold.read()["files"])))
        self.assertEqual(named, [(good, {"0": "src/a.rs", "1": "src/b.rs"})], "both can still need the copies")
        self.assertEqual(hold.read()["files"], {"0": "src/a.rs"})
        hold.release()
        self.assertEqual(([p.name for p in good], len(problems)), (["b.rs"], 1))
        self.assertEqual((self.restore()[0], self.path.read_bytes()), (0, b"fixed\n"))

    def test_a_missing_file_comes_back(self):
        if os.name != "nt":
            self.addCleanup(os.umask, os.umask(0o022))
            self.path.chmod(0o700)
        mode = self.path.stat().st_mode
        hold = self.undo()
        self.path.unlink()
        self.assertEqual(hold.put_back(), ([self.path], []))
        self.assertEqual((self.path.read_bytes(), self.path.stat().st_mode), (b"fixed\n", mode))
        hold.release()

    @unittest.skipIf(os.name == "nt", "Windows has no such access rights")
    def test_the_copies_of_a_private_file_are_private(self):
        self.addCleanup(os.umask, os.umask(0))
        self.path.chmod(0o600)
        hold = self.undo()
        self.path.write_bytes(b"new work\n")
        hold.put_back()
        copies = [p for p in self.inner.rglob("*") if p.is_file() and p.read_bytes() in (b"fixed\n", b"undone\n")]
        self.assertEqual({p.name: p.stat().st_mode & 0o077 for p in copies}, {"0.fixed": 0, "0.undone": 0, "a.rs": 0})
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
        shutil.rmtree(self.inner)
        self.inner.mkdir()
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
        first, real = [], holds.Hold.read

        def read(hold):
            record = real(hold)  # the other system's check gets the project right after this one has looked
            if not first:
                first.append(None)
                first[0] = holds.Hold(self.root)
            return record
        with mock.patch.object(holds, "lock"), mock.patch.object(holds.Hold, "read", read), self.assertRaisesRegex(holds.Busy, "just started"):
            holds.Hold(self.root)
        hold = first[0]
        hold.save(edits.plan([{"file": "src/a.rs", "old": "fixed", "new": "undone"}], self.root)[0])
        self.assertTrue(self.has_its_lock(hold))
        self.assertEqual(hold.put_back(), ([self.path], []))
        hold.release()
        self.assertEqual([p.name for p in self.root.iterdir()], ["src"])

    @unittest.skipIf(os.name == "nt", "Windows renames no folder while a file in it is open")
    def test_a_folder_that_is_replaced_while_a_check_starts(self):
        """The check before it, on another system, takes the folder away, and a third check makes a new one."""
        real = holds.Hold.read

        def read(hold):
            self.inner.rename(self.root / "aside")
            self.inner.mkdir()
            (self.inner / "lock").write_bytes(b"")
            return real(hold)
        with mock.patch.object(holds.Hold, "read", read), self.assertRaisesRegex(holds.Busy, "keeps changing"):
            holds.Hold(self.root)
        self.assertEqual([p.name for p in self.inner.iterdir()], ["lock"], "a record without its lock would let others in")

    @unittest.skipIf(os.name == "nt", "Windows renames no folder while a file in it is open")
    def test_a_lock_that_belongs_to_no_folder_any_more_is_tried_again(self):
        real, moved = holds.lock, []

        def lock(handle):
            if not moved:
                moved.append(self.inner.rename(self.root / "aside"))
            real(handle)
        with mock.patch.object(holds, "lock", lock):
            hold = holds.Hold(self.root)
        self.assertTrue(self.has_its_lock(hold))
        hold.release()

    def test_the_end_of_a_check_leaves_the_next_one_alone(self):
        hold = self.undo()
        hold.put_back()
        record = json.dumps({**hold.record, "files": {"0": "src/a.rs"}})
        (self.inner / holds.RECORD).write_text(record)  # the next check has the lock by now, and has changed files
        moved = []
        with mock.patch.object(os, "rename", self.before(os.rename, lambda source, *_: moved.append(Path(source)))):
            hold.release()
        self.assertNotIn(self.inner, moved, "not even for a moment")
        self.assertEqual((self.inner / holds.RECORD).read_text(), record)
        self.assertTrue((self.inner / "0.fixed").exists())

    def has_its_lock(self, hold):
        return os.path.samestat(os.fstat(hold.handle.fileno()), os.stat(self.inner / "lock"))

    def test_another_system_that_comes_while_a_check_ends(self):
        """At whatever moment it gets the project, its lock and its record must stay: without them a third check would come in."""
        for kept in (False, True):
            for moment in range(40):
                mine = self.undo()
                if kept:
                    self.path.write_bytes(b"new work\n")
                mine.put_back()
                here, others = [], []

                def comes(*_):
                    here.append(None)
                    if len(here) == moment + 1:
                        with mock.patch.object(holds, "lock"), mock.patch.object(holds, "this_system", return_value="WSL Other on there"):
                            try:
                                others.append(holds.Hold(self.root))
                                others[0].write({"0": "src/a.rs"})
                            except (holds.Busy, FileNotFoundError):
                                pass
                rename, unlink, rmdir = (mock.patch.object(os, name, self.before(getattr(os, name), comes)) for name in ("rename", "unlink", "rmdir"))
                with rename, unlink, rmdir:
                    mine.release()
                for other in others:
                    if other.record and other.record["files"]:
                        self.assertTrue((self.inner / "lock").exists() and self.has_its_lock(other), (kept, moment))
                        self.assertEqual(json.loads((self.inner / holds.RECORD).read_text()), other.record)
                    other.handle.close()
                shutil.rmtree(self.inner, ignore_errors=True)
                self.path.write_bytes(b"fixed\n")
                if len(here) <= moment:
                    break
            else:
                self.fail("the check never ended")

    def test_a_check_that_is_cut_off_while_the_one_before_it_ends(self):
        """Where an open file keeps a folder in its place, the lock goes first, and the next check can come in between."""
        mine, real, moves = self.undo(), os.rename, []
        mine.put_back()

        def rename(source, target):
            if Path(source) == self.inner and holds.FOLDER in Path(target).name:
                moves.append(target)
                if len(moves) == 1:
                    raise PermissionError(13, "a file in it is open")
                if len(moves) == 2:
                    self.cut_off()
            real(source, target)
        with mock.patch.object(os, "rename", rename):
            mine.release()
        self.assertEqual((len(moves), self.path.read_bytes()), (2, b"undone\n"))
        status, out = self.restore()
        self.assertEqual((status, self.path.read_bytes()), (0, b"fixed\n"), out)
        self.assertEqual([p.name for p in self.root.iterdir()], ["src"])

    @staticmethod
    def before(real, step):
        def call(*arguments, **options):
            step(*arguments)
            return real(*arguments, **options)
        return call

    @unittest.skipUnless(os.name == "nt", "elsewhere a folder can be renamed while someone has a file in it open")
    def test_someone_who_looks_into_the_folder_when_a_check_ends(self):
        hold = self.undo()
        hold.put_back()
        with open(self.inner / holds.RECORD, "rb"):
            hold.release()
        self.assertTrue(self.inner.exists())
        self.assertIn("nothing to put back", self.restore()[1])
        self.assertEqual([p.name for p in self.root.iterdir()], ["src"])

    @unittest.skipUnless(os.name == "nt", "elsewhere an open file can be deleted")
    def test_someone_who_reads_a_copy_for_a_moment_when_a_check_ends(self):
        """A virus scanner opens a file right after the folder was moved."""
        hold, real, opened = self.undo(), os.rename, []
        hold.put_back()

        def rename(source, target):
            real(source, target)
            if holds.FOLDER in str(target) and not opened:
                opened.append(open(Path(target) / "0.fixed", "rb"))
                threading.Timer(0.3, opened[0].close).start()
        with mock.patch.object(os, "rename", rename):
            hold.release()
        self.assertTrue(opened)
        self.assertEqual([p.name for p in self.root.iterdir()], ["src"])

    def test_a_fix_is_out_only_while_files_are_changed(self):
        self.assertFalse(holds.without_fix(self.root))
        hold = holds.Hold(self.root)
        self.assertFalse(holds.without_fix(self.root), "nothing is changed yet")
        hold.save(edits.plan([{"file": "src/a.rs", "old": "fixed", "new": "undone"}], self.root)[0])
        self.assertTrue(holds.without_fix(self.root))
        hold.put_back()
        self.assertFalse(holds.without_fix(self.root))
        (self.inner / holds.RECORD).write_text("[")
        self.assertTrue(holds.without_fix(self.root), "nobody can say what this record meant")
        (self.inner / holds.RECORD).unlink()
        hold.release()

    def test_a_record_that_changes_while_it_is_read(self):
        self.cut_off()
        real, tried = Path.read_bytes, []

        def read_bytes(path):
            if path.name == holds.RECORD and not tried:
                tried.append(None)
                raise PermissionError(13, "Permission denied")
            return real(path)
        with mock.patch.dict(os.environ, {"WSL_DISTRO_NAME": "Other"}), mock.patch.object(Path, "read_bytes", read_bytes), \
                self.assertRaisesRegex(holds.Busy, "was started on"):
            holds.Hold(self.root)
        self.assertEqual(tried, [None])

        def gone(path):
            path.unlink(missing_ok=True)
            return real(path)
        with mock.patch.object(Path, "read_bytes", gone):
            hold = holds.Hold(self.root)
        self.assertEqual(hold.record["files"], {})
        hold.release()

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

    def test_logs_on_a_disk_without_locks(self):
        with mock.patch.object(holds, "lock", side_effect=OSError(errno.ENOLCK, "No locks available")):
            with holds.log_folder(self.folder / "rust-check") as logs:
                self.assertEqual(os.listdir(logs), ["lock"])

    def test_someone_who_looks_at_a_log_folder_while_its_check_begins(self):
        real, tries = holds.lock, []

        def lock(handle):
            tries.append(None)
            if len(tries) < 4:
                raise BlockingIOError
            real(handle)
        check = holds.log_folder(self.folder / "rust-check")
        with mock.patch.object(holds, "lock", lock):
            logs = check.__enter__()
        self.assertTrue(holds.is_running(logs))
        check.__exit__(None, None, None)
        self.assertFalse(holds.is_running(logs))

    def test_a_check_that_has_just_begun_counts_as_running(self):
        """It makes its folder, then the file lock in it, and then locks that."""
        self.put("logs/run/1-fmt.log", "x")
        run, file = self.folder / "logs/run", self.put("logs/notes.txt", "x")
        before = time.time() - 60
        with mock.patch.object(holds, "STARTING", 5):
            self.assertTrue(holds.is_running(run))
            os.utime(run, (before, before))
            self.assertFalse(holds.is_running(run))
            self.put("logs/run/lock", "")
            self.assertTrue(holds.is_running(run))
            os.utime(run / "lock", (before, before))
            self.assertFalse(holds.is_running(run))
            self.assertFalse(holds.is_running(file))
            self.assertFalse(holds.is_running(self.folder / "logs/gone"))

    def test_a_log_folder_is_locked_until_its_check_ends(self):
        check, logs = self.start_check("logs")
        self.assertTrue(holds.is_running(logs))
        self.kill_check(check, logs)
        self.assertFalse(holds.is_running(logs))
        (logs / "lock").unlink()
        self.assertFalse(holds.is_running(logs), "a log folder from before there was a lock")

    def test_the_folders_of_a_workspace(self):
        ws, outside = self.folder / "ws", self.folder / "outside"
        about = {"workspace_root": str(ws), "workspace_members": ["one", "out"], "packages": [
            {"id": i, "manifest_path": str(folder / "Cargo.toml")} for i, folder in (("one", ws / "one"), ("out", outside), ("dep", self.folder / "dep"))]}
        self.assertEqual(holds.folders(about), [ws, outside])
        for project, held in ((ws, ws), (ws / "one", ws), (outside, outside), (outside / "src", outside)):
            self.assertEqual(holds.held_by(about, project), held)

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
