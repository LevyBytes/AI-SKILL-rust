"""Tests for clean_builds.py: listing changes nothing; deleting names each item first, stops on a key and leaves the rest."""
import contextlib
import io
import os
import re
import shutil
import stat
import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from made_builds import Builds
from support import SCRIPTS, needs_cargo
from terminals import COLUMNS, Terminal

import build_output as output
import clean_builds
import live_terminal
import revert_check
import rust_check
from live_terminal import Progress, printable, size_text

WINDOWS = os.name == "nt"
HIDDEN = getattr(subprocess, "CREATE_NO_WINDOW", 0)
SLOW = ("import sys, time; sys.dont_write_bytecode = True; sys.path.insert(0, {scripts!r}); import clean_builds as c; real = c.Folder.remove\n"
        "def slow(*a):\n    time.sleep({pause}); return real(*a)\n"
        "c.Folder.remove = slow; sys.exit(c.main(sys.argv[1:]))")


class After:
    """Stands in for Stop: nobody presses a key until the script has asked some number of times."""

    def __init__(self, asks=None):
        self.asks, self.why, self.over = asks, None, False

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.over = True

    def __call__(self):
        if self.asks is not None:
            self.asks -= 1
            if self.asks < 0:
                self.why = "a key was pressed"
        return self.why is not None


class Case(Builds):
    def delete(self, *arguments, stop=None):
        """Exit status and output of a deletion, with a stand-in for the person at the keyboard."""
        stand_in = mock.Mock(return_value=After(stop))
        stand_in.possible.return_value = True
        shown = io.StringIO()
        with mock.patch.object(clean_builds, "Stop", stand_in), contextlib.redirect_stdout(shown), contextlib.redirect_stderr(shown):
            a = clean_builds.parser().parse_args(["delete", *map(str, arguments)])
            try:
                code = clean_builds.delete_parts(a)
            except clean_builds.Refusal as error:
                return 2, str(error)
        return code, shown.getvalue()

    def left(self, name="target/debug"):
        """What is in a profile folder beside Cargo's lock files, which always stay."""
        return sorted(set(os.listdir(self.folder / name)) - set(output.LOCKS))

    def swap(self, folder, target):
        """Put a link in the place of a folder. Returns where the folder went."""
        away = self.folder / f"away-{folder.name}"
        folder.rename(away)
        if WINDOWS:
            import _winapi
            _winapi.CreateJunction(str(target), str(folder))
        else:
            folder.symlink_to(target)
        return away

    def named(self, text):
        """The items a deletion named, below the line that says it starts."""
        lines = re.split(r"^DELETING .*$", text, flags=re.M)[1].split("\n\n")[0].splitlines()
        return [os.path.relpath(x, self.folder).replace(os.sep, "/") for x in lines if x and x[0] not in " ["]

    def list(self, *arguments, code=0):
        got, text = self.run_script("clean_builds.py", *arguments)
        self.assertEqual(got, code, text)
        return text


class Listing(Case):
    def test_it_changes_nothing(self):
        self.make(profiles=("debug", "release"))
        before = self.files()
        text = self.list("list", ".")
        self.assertEqual(self.files(), before)
        self.assertIn("Nothing was deleted.", text)

    def test_every_part_is_shown_and_debug_is_chosen(self):
        self.make(profiles=("debug", "release"))
        self.age(self.folder, 3)
        text = self.list()
        rows = {row[4:].strip().split("  ")[0]: row for row in text.splitlines() if " files" in row}
        self.assertEqual(sorted(rows), ["debug", "doc", "incremental", "release", "tmp"])
        self.assertEqual([name for name, row in rows.items() if "*" in row], ["debug"])
        self.assertIn("3 days ago", rows["debug"])
        self.assertIn("programs: planner", rows["release"])
        self.assertIn("* chosen by --part debug: 1 folder, 7 KB would come back", text)
        self.assertIn(f"delete {clean_builds.quoted(self.folder / 'target/debug')}\n", text)

    def test_choosing_parts(self):
        self.make(profiles=("debug", "release", "ci"))
        self.put("target/flycheck3/stdout", "x")
        for names, expected in ((("--part", "release"), ["release"]), (("--part", "dev,bench"), ["debug", "release"]),
                                (("--part", "ci", "--part", "doc"), ["ci", "doc"]), (("--part", "incremental"), ["incremental"] * 3),
                                (("--part", "release,incremental"), ["incremental", "incremental", "release"]),
                                (("--part", "all"), ["ci", "debug", "doc", "flycheck3", "release"]),
                                (("--part", "all,tmp"), ["ci", "debug", "doc", "flycheck3", "release", "tmp"])):
            with self.subTest(names):
                rows = [row for row in self.list(".", *names).splitlines() if row.startswith("  * ")]
                self.assertEqual(sorted(row[4:].split()[0] for row in rows), expected)

    def test_an_empty_incremental_folder_is_not_shown(self):
        self.make()
        shutil.rmtree(self.folder / "target/debug/incremental/planner-1a2b")
        self.assertNotIn("incremental", self.list("."))

    def test_an_old_cache_in_a_profile_that_is_in_use(self):
        self.make()
        self.age(self.folder / "target/debug/incremental", 3)
        text = self.list("list", ".", "--part", "incremental", "--save", "builds.txt")
        self.assertRegex(text, r"\*   incremental .* 3 days ago")
        saved = (self.folder / "builds.txt").read_text("utf-8").splitlines()
        self.assertIn(str(self.folder / "target/debug/incremental"), saved, "the rest of the profile is new, but this folder is not")

    def test_a_part_that_is_nowhere(self):
        self.make()
        self.assertIn("no part is named relaese; there are: debug, doc, incremental, tmp", self.list(".", "--part", "relaese"))

    def test_nothing_found(self):
        self.assertIn("no Rust build output in", self.list("."))
        self.assertIn("is not a folder", self.list("nowhere", code=2))

    def test_a_saved_list(self):
        self.make("old/target", profiles=("debug", "release"))
        self.make("new/target")
        self.make("left out/target")
        self.age(self.folder / "old", 3)
        text = self.list("list", ".", "--exclude", "left out", "--save", "builds.txt")
        self.assertIn(f"--from {clean_builds.quoted(self.folder / 'builds.txt')}", text)
        saved = (self.folder / "builds.txt").read_text("utf-8")
        named = [line for line in saved.splitlines() if line and not line.startswith("#")]
        self.assertEqual(named, [str(self.folder / "old/target/debug")])
        self.assertIn(f"# {self.folder / 'new/target/debug'}", saved)
        self.assertIn("Left out, because it may still be in use", saved)
        self.assertNotIn("left out/target", saved.replace(os.sep, "/"))
        self.assertIn("exists already", self.list("list", ".", "--save", "builds.txt", code=2))
        self.assertEqual((self.folder / "builds.txt").read_text("utf-8"), saved)

    def test_a_saved_list_starts_with_the_largest(self):
        self.make("a/target")
        self.make("b/target", more=())
        self.put("a/target/debug/build/planner/0123456789abcdef/out/big.bin", "x" * 9000)
        self.age(self.folder, 3)
        self.list("list", ".", "--part", "debug,doc", "--save", "builds.txt")
        saved = (self.folder / "builds.txt").read_text("utf-8").splitlines()
        self.assertEqual([line for line in saved if line and not line.startswith("#")],
                         [str(self.folder / name) for name in ("a/target/debug", "b/target/debug", "a/target/doc")])

    @needs_cargo
    def test_a_list_that_cannot_be_saved(self):
        self.make()
        before = self.files()
        text = self.list("--save", "nowhere/builds.txt", code=2)
        self.assertRegex(text, "nowhere.* is not a folder")
        self.assertNotIn("Traceback", text)
        self.assertEqual(self.files(), before)
        real = clean_builds.next_step

        def late(a, *more):  # someone makes the file while the script searches
            a.save.write_text("mine")
            real(a, *more)
        out, errors = (io.TextIOWrapper(io.BytesIO()) for _ in range(2))
        with mock.patch.object(clean_builds, "next_step", late), contextlib.redirect_stdout(out), contextlib.redirect_stderr(errors):
            status = clean_builds.main(["list", str(self.folder), "--save", str(self.folder / "builds.txt")])
            errors.flush()
        self.assertEqual((status, (self.folder / "builds.txt").read_text()), (2, "mine"))
        self.assertIn("clean_builds cannot do this", errors.buffer.getvalue().decode())

    @unittest.skipIf(WINDOWS or os.geteuid() == 0, "needs folders that this account cannot read")
    def test_a_folder_that_cannot_be_read(self):
        self.make(profiles=("debug", "release"))
        for name in ("doc", "release/build"):
            closed = self.folder / "target" / name
            closed.chmod(0)
            self.addCleanup(closed.chmod, 0o755)
        text = self.list()
        self.assertNotIn("Traceback", text)
        self.assertRegex(text, r"\* debug ")
        self.assertRegex(text, r"cannot go now: cannot be read: .*release/build")
        code, text = self.delete(self.folder / "target/debug")
        self.assertEqual((code, self.left()), (0, []), text)

    def test_a_build_folder_outside_the_project(self):
        self.crate()
        self.put("Cargo.toml", '[package]\nname = "demo"\nversion = "0.1.0"\nedition = "2021"\n')
        (self.folder / "elsewhere").mkdir()
        project = self.folder / "project"
        project.mkdir()
        for name in ("Cargo.toml", "src"):
            shutil.move(self.folder / name, project / name)
        self.make("elsewhere/shared")
        self.put("project/.cargo/config.toml", "[build]\ntarget-dir = '../elsewhere/shared'\n")
        self.assertIn(str(Path("elsewhere/shared")), self.list("list", "project"))
        self.assertIn("no Rust build output", self.list("list", "project", "--exclude", "elsewhere"))

    def test_a_reader_that_ends_early(self):
        for i in range(40):
            self.make(f"{i}/target")
        started = subprocess.Popen([sys.executable, "-B", str(SCRIPTS / "clean_builds.py"), "list", str(self.folder)], stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, creationflags=HIDDEN)
        started.stdout.close()
        self.assertEqual((started.stderr.read(), started.wait(60)), (b"", 3))
        started.stderr.close()

    def test_a_broken_project_is_searched_all_the_same(self):
        self.put("Cargo.toml", "[package\n")
        self.make()
        text = self.list()
        self.assertIn("note: cargo did not say where this project builds", text)
        self.assertIn("1 build folder", text)


class Deleting(Case):
    def test_the_names_shown_are_what_is_gone(self):
        self.make(profiles=("debug", "release"))
        before, locks = self.files(), [os.stat(self.folder / "target/debug" / name).st_ino for name in output.LOCKS]
        code, text = self.delete(self.folder / "target/debug")
        self.assertEqual(code, 0, text)
        gone = sorted(set(before) - set(self.files()))
        self.assertEqual(sorted(self.named(text)), gone)
        self.assertEqual(gone, sorted(n for n in before if n.startswith("target/debug/") and os.path.basename(n) not in output.LOCKS))
        self.assertEqual([os.stat(self.folder / "target/debug" / name).st_ino for name in output.LOCKS], locks,
                         "a build that waits has these files open, and the next build must meet the same ones")
        self.assertIn("The profile folders stay", text)
        self.assertEqual({k: v for k, v in before.items() if k not in gone and v}, {k: v for k, v in self.files().items() if v})
        self.assertIn("7 KB came back", text)

    def test_what_cargo_did_not_make_stays(self):
        self.make()
        self.put("target/debug/data.sqlite", "mine")
        code, text = self.delete(self.folder / "target/debug")
        self.assertEqual(code, 0, text)
        self.assertIn("stays, not made by Cargo: data.sqlite (1 KB)", text)
        self.assertEqual(sorted(os.listdir(self.folder / "target/debug")),
                         [".cargo-artifact-lock", ".cargo-build-lock", ".cargo-lock", "data.sqlite"])

    def test_someones_work_deep_in_the_output_stays_with_its_folders(self):
        self.make(old=True, more=())
        self.put("target/debug/deps/data/results.sqlite", "mine")
        code, text = self.delete(self.folder / "target/debug")
        self.assertEqual(code, 0, text)
        self.assertIn("stays, not made by Cargo: deps/data (1 KB)", text)
        self.assertEqual(sorted(k for k in self.files() if k.startswith("target/debug/")), [
            "target/debug/.cargo-lock", "target/debug/deps", "target/debug/deps/data", "target/debug/deps/data/results.sqlite"])

    def test_a_stop_after_the_last_item_leaves_nothing_unfinished(self):
        self.make(more=())
        for asks in range(1, 60):
            code, text = self.delete(self.folder / "target/debug", stop=asks)
            self.assertEqual((code, "Not finished:" in text or "Nothing was deleted" in text), (3, True) if self.left() else (0, False), text)
            if not self.left():
                return
            self.make(more=())
        self.fail("it never finished")

    def test_when_nobody_can_read_the_names_nothing_is_deleted(self):
        self.make()
        before = self.files()
        real, printed = clean_builds.Screen.put, []

        def put(screen, text):
            printed.append(text)
            if "DELETING" in "".join(printed) and "DELETING" not in text:
                raise clean_builds.ScreenGone
            real(screen, text)

        with mock.patch.object(clean_builds.Screen, "put", put), self.assertRaises(clean_builds.ScreenGone):
            self.delete(self.folder / "target/debug")
        self.assertEqual(self.files(), before)

    def test_an_emptied_profile_is_not_listed_again(self):
        self.make(profiles=("debug", "wasm32-unknown-unknown/debug"), more=())
        triple = self.folder / "target/wasm32-unknown-unknown/debug"
        self.assertEqual(self.delete(triple)[0], 0)
        text = self.list(".", "--part", "all")
        self.assertNotIn("wasm32", text)
        self.assertIn("1 build folder in", text)
        self.assertEqual(self.delete(self.folder / "target/debug")[0], 0)
        self.assertIn("no Rust build output in", self.list("."))
        code, text = self.delete(self.folder / "target/debug", triple)
        self.assertEqual((code, text.count("already empty:")), (0, 2), text)

    def test_a_key_during_the_second_reading(self):
        self.make()
        for i in range(500):
            self.put(f"target/debug/incremental/planner-1a2b/s-1/{i}.o", "x")
        before = self.files()
        part = output.find_part(output.extended(self.folder / "target/debug"))
        work = clean_builds.Deletion([(part, output.Reader().read(part))], clean_builds.Screen(io.StringIO()), After(3))
        work.run({})
        self.assertEqual((self.files(), work.unfinished), (before, [part.path]))

    def test_a_stop_does_not_wait_for_a_disk_that_does_not_answer(self):
        self.make()
        part, answer = output.find_part(output.extended(self.folder / "target/debug")), threading.Event()
        self.addCleanup(answer.set)
        began = time.monotonic()
        with mock.patch.object(output.Reader, "read", lambda *_: answer.wait(20)), self.assertRaises(clean_builds.Stopped):
            clean_builds.read_all([part], clean_builds.Screen(io.StringIO()), After(0))
        self.assertLess(time.monotonic() - began, 5)

    def test_after_a_stop_the_readers_end_at_the_next_name(self):
        self.make()
        part, ended = output.find_part(output.extended(self.folder / "target/debug")), threading.Event()

        def read(reader, _):
            end = time.monotonic() + 20
            while time.monotonic() < end:
                time.sleep(0.01)
                try:
                    reader.step()
                except clean_builds.Stopped:
                    ended.set()
                    raise
        with mock.patch.object(output.Reader, "read", read), self.assertRaises(clean_builds.Stopped):
            clean_builds.read_all([part], clean_builds.Screen(io.StringIO()), After(0))
        self.assertTrue(ended.wait(5))

    def test_after_a_stop_the_script_ends_even_when_a_disk_never_answers(self):
        script = ("import io, sys, threading; sys.path.insert(0, sys.argv[1]); import clean_builds as c\n"
                  "c.output.Reader.read = lambda *_: threading.Event().wait()\n"
                  "try:\n    c.read_all([None] * 9, c.Screen(io.StringIO()), lambda: True)\nexcept c.Stopped:\n    print('stopped')\n")
        done = subprocess.run([sys.executable, "-B", "-c", script, SCRIPTS], capture_output=True, timeout=20, creationflags=HIDDEN)
        self.assertEqual((done.returncode, done.stdout.split(), done.stderr), (0, [b"stopped"], b""))

    def test_after_a_stop_no_reader_takes_another_part(self):
        go, read = threading.Event(), []
        self.addCleanup(go.set)
        with mock.patch.object(output.Reader, "read", lambda _, part: read.append(part) or go.wait(20)):
            with self.assertRaises(clean_builds.Stopped):
                clean_builds.read_all([None] * 50, clean_builds.Screen(io.StringIO()), After(0))
            go.set()
            time.sleep(0.3)
        self.assertLessEqual(len(read), clean_builds.READERS)

    def test_every_part_is_read_once_and_an_error_is_not_lost(self):
        read, parts = [], [str(i) for i in range(50)]
        with mock.patch.object(output, "in_use", lambda _: None), mock.patch.object(output, "out_of_sight", lambda _: None):
            with mock.patch.object(output.Reader, "read", lambda _, part: read.append(part) or output.Content(newest=int(part.path))):
                contents = clean_builds.read_all([mock.Mock(path=p) for p in parts], clean_builds.Screen(io.StringIO()))
            self.assertEqual([c.newest for c in contents], list(range(50)))
            self.assertEqual(sorted(p.path for p in read), sorted(parts))
            with mock.patch.object(output.Reader, "read", side_effect=MemoryError), self.assertRaises(MemoryError):
                clean_builds.read_all([mock.Mock(path=p) for p in parts], clean_builds.Screen(io.StringIO()))

    def test_the_logs_of_a_check_that_is_running(self):
        self.make()
        old = self.put("target/rust-check/20191231-235959-1/1-fmt.log", "x")
        check, logs = self.start_check("target/rust-check")
        code, text = self.delete(self.folder / "target/rust-check")
        self.assertEqual(code, 1, text)
        self.assertIn(f"SKIPPED: a check writes its logs there now: {logs}", text)
        self.assertEqual((old.read_text(), (logs / "1-fmt.log").read_text()), ("x", "the output so far"))
        check.communicate()
        code, text = self.delete(self.folder / "target/rust-check")
        self.assertEqual((code, (self.folder / "target/rust-check").exists()), (0, False), text)

    def test_the_logs_of_a_check_that_has_just_begun(self):
        self.make()
        self.put("target/rust-check/20191231-235959-1/lock", "")
        with mock.patch.object(output.holds, "STARTING", 5):
            code, text = self.delete(self.folder / "target/rust-check")
        self.assertEqual(code, 1, text)
        self.assertIn("SKIPPED: a check writes its logs there now", text)
        self.assertEqual(self.delete(self.folder / "target/rust-check")[0], 0)

    def test_a_check_that_starts_after_the_review(self):
        self.make()
        self.put("target/rust-check/20191231-235959-1/1-fmt.log", "x")
        real, checks = clean_builds.review, []

        def review(*arguments):
            checks.append(self.start_check("target/rust-check"))
            return real(*arguments)
        with mock.patch.object(clean_builds, "review", review):
            code, text = self.delete(self.folder / "target/rust-check")
        self.assertEqual(code, 1, text)
        self.assertIn("a check writes its logs there now", text)
        self.assertEqual((checks[0][1] / "1-fmt.log").read_text(), "the output so far")

    @unittest.skipUnless(os.path.isdir("/proc/self/fd"), "Linux")
    def test_no_folder_stays_open(self):
        for stop in (None, 6):
            self.make()
            before = len(os.listdir("/proc/self/fd"))
            self.delete(self.folder / "target/debug", self.folder / "target/doc", stop=stop)
            self.assertEqual(len(os.listdir("/proc/self/fd")), before)

    def test_control_c_cannot_cut_the_report_off(self):
        self.make()
        real, seen = clean_builds.report, []

        def report(work, left, before, seconds, stop, screen):
            seen.append(stop.over)
            return real(work, left, before, seconds, stop, screen)
        with mock.patch.object(clean_builds, "report", report):
            self.assertEqual(self.delete(self.folder / "target/debug")[0], 0)
        self.assertEqual(seen, [False])
        for command, claim in (("list", True), ("delete", False)):
            errors = io.TextIOWrapper(io.BytesIO())
            with mock.patch.object(clean_builds, f"{command}_{'parts' if command == 'delete' else 'builds'}", side_effect=KeyboardInterrupt), \
                    contextlib.redirect_stdout(io.TextIOWrapper(io.BytesIO())), contextlib.redirect_stderr(errors):
                self.assertEqual(clean_builds.main([command]), 3)
                errors.flush()
            self.assertEqual(b"nothing was deleted" in errors.buffer.getvalue(), claim)

    def test_a_folder_that_is_swapped_for_a_link(self):
        """Between the reading and the deletion, one of the folders on the way to a file becomes a link to someone's files."""
        unit = "target/debug/build/planner/0123456789abcdef"
        for swapped, below in ((f"{unit}/out", ""), ("target/debug/build", "planner/0123456789abcdef/out/")):
            with self.subTest(swapped):
                self.make()
                mine, real, times = self.put(f"mine/{below}planner.exe", "mine"), output.Reader.read, []

                def read(reader, part):
                    content = real(reader, part)
                    times.append(part)
                    if len(times) == 2:
                        self.swap(self.folder / swapped, self.folder / "mine")
                    return content
                with mock.patch.object(output.Reader, "read", read):
                    code, text = self.delete(self.folder / "target/debug")
                self.assertEqual((code, mine.read_text()), (1, "mine"), text)
                self.assertIn("NOT DELETED: a link has taken the place of this folder or of one above it", text)
                os.rmdir(self.folder / swapped) if WINDOWS else os.unlink(self.folder / swapped)
                shutil.rmtree(self.folder / "target")
                shutil.rmtree(self.folder / "mine")
                shutil.rmtree(self.folder / f"away-{Path(swapped).name}")

    def test_a_folder_that_is_swapped_while_it_is_open(self):
        self.put("open/a.txt", "a")
        mine = self.put("mine/a.txt", "mine")
        folder = clean_builds.Folder(output.extended(self.folder / "open"))
        try:
            if WINDOWS:
                with self.assertRaises(PermissionError):
                    self.swap(self.folder / "open", self.folder / "mine")
                away = self.folder / "open"
            else:
                away = self.swap(self.folder / "open", self.folder / "mine")
            self.assertIsNone(folder.remove("a.txt", False, False))
        finally:
            folder.close()
        self.assertEqual((os.listdir(away), mine.read_text()), ([], "mine"))
        with self.assertRaises(FileNotFoundError):
            clean_builds.Folder(output.extended(self.folder / "nowhere"))

    @unittest.skipIf(WINDOWS, "Windows has no such access rights")
    def test_the_access_rights_of_folders_that_stay(self):
        self.make(old=True)
        self.put("target/debug/deps/notes.txt", "mine")
        for name in ("target", "target/debug/deps"):
            (self.folder / name).chmod(0o555)
            self.addCleanup((self.folder / name).chmod, 0o755)
        code, text = self.delete(self.folder / "target/doc", self.folder / "target/debug")
        self.assertEqual((code, self.left(), os.listdir(self.folder / "target/debug/deps")), (0, ["deps"], ["notes.txt"]), text)
        self.assertFalse((self.folder / "target/doc").exists())
        self.assertEqual([(self.folder / n).stat().st_mode & 0o777 for n in ("target", "target/debug/deps")], [0o555, 0o555])

    @unittest.skipUnless(WINDOWS, "elsewhere the mark on a file does not matter")
    def test_a_read_only_file_that_stays_is_read_only_again(self):
        self.make()
        stays = self.put("target/debug/build/planner/0123456789abcdef/out/stays.txt", "x")
        stays.chmod(0o444)
        self.addCleanup(stays.chmod, 0o666)
        real = os.unlink

        def unlink(path, **options):
            if str(path).endswith("stays.txt"):
                raise PermissionError(13, "in use")
            real(path, **options)
        with mock.patch.object(clean_builds.os, "unlink", unlink):
            code, text = self.delete(self.folder / "target/debug")
        self.assertEqual((code, stays.stat().st_mode & 0o222), (1, 0), text)

    def test_only_the_incremental_folder(self):
        self.make()
        code, text = self.delete(self.folder / "target/debug/incremental")
        self.assertEqual(code, 0, text)
        self.assertFalse((self.folder / "target/debug/incremental").exists())
        self.assertTrue((self.folder / "target/debug/planner.d").exists())

    def test_a_key_stops_it_before_every_item(self):
        self.make(more=())
        total = len(self.named(self.delete(self.folder / "target/debug")[1]))
        for done in range(total):
            with self.subTest(done=done):
                shutil.rmtree(self.folder / "target", ignore_errors=True)
                self.make(more=())
                before = self.files()
                for asks in range(1, total + 9):  # the script also asks while it reads, at least once
                    shutil.rmtree(self.folder / "target", ignore_errors=True)
                    self.make(more=())
                    code, text = self.delete(self.folder / "target/debug", stop=asks)
                    if "DELETING" in text and len(self.named(text)) == done:
                        break
                gone = set(before) - set(self.files())
                self.assertEqual(set(self.named(text)), gone)
                self.assertEqual(code, 3, text)
                self.assertIn("STOPPED: a key was pressed. Only what is named above was deleted.", text)
                self.assertIn("Not finished:", text)
            if done > 6:
                break

    def test_a_key_during_the_review(self):
        self.make()
        before = self.files()
        code, text = self.delete(self.folder / "target/debug", stop=0)
        self.assertEqual((code, self.files()), (3, before))
        self.assertIn("Nothing was deleted.", text)

    def test_a_list(self):
        self.make("a/target", profiles=("debug", "release"))
        self.make("b/target")
        listing = self.put("builds.txt", f"\ufeff# a note\r\n{self.folder / 'a/target/debug'}\r\n\r\n# {self.folder / 'b/target/debug'}\r\n"
                                         f"{self.folder / 'gone/target/debug'}\r\n")
        code, text = self.delete("--from", listing)
        self.assertEqual(code, 0, text)
        self.assertEqual(text.count("already gone:"), 1)
        self.assertEqual(self.left("a/target/debug"), [])
        self.assertTrue((self.folder / "a/target/release/planner.d").exists())
        self.assertTrue((self.folder / "b/target/debug/planner.d").exists())

    def test_a_list_in_other_encodings(self):
        for encoding in ("utf-16", "utf-8-sig", "utf-8"):
            self.make()
            code, text = self.delete("--from", self.put("builds.txt", f"# \xe4\r\n{self.folder / 'target/debug'}\r\n".encode(encoding)))
            self.assertEqual((code, self.left()), (0, []), text)
        self.make()
        code, text = self.delete("--from", self.put("builds.txt", str(self.folder / "target/debug").encode("utf-16-le")))
        self.assertEqual((code, bool(self.left())), (2, True), text)
        self.assertIn("UTF-8", text)

    def test_the_emptied_folder_itself_cannot_go(self):
        """A terminal that stands in the folder keeps it on Windows. The same command must work again afterwards."""
        self.make("a/target")
        self.make("b/target")
        part, real = self.folder / "a/target/doc", os.rmdir

        def rmdir(path, **options):
            if os.path.basename(path) == "doc":
                raise OSError(5, "in use")
            real(path, **options)
        with mock.patch.object(clean_builds.os, "rmdir", rmdir):
            code, text = self.delete(part)
        self.assertEqual((code, list(part.iterdir())), (1, []), text)
        code, text = self.delete(part, self.folder / "b/target/doc")
        self.assertEqual((code, (self.folder / "b/target/doc").exists()), (0, False), text)
        self.assertIn(f"already empty: {part}", text)
        self.assertNotIn("not made by Cargo", self.list("a"))

    def test_one_wrong_name_stops_everything(self):
        self.make()
        self.put("src/main.rs", "fn main() {}")
        before = self.files()
        for wrong, word in ((self.folder / "src", "no part of a Rust build folder"),
                            (self.folder / "target", "a whole build folder; name its parts: debug, debug/incremental, doc, tmp"),
                            (self.folder / "target/debug/build", "no part of a Rust build folder"), (self.folder, "no part")):
            code, text = self.delete(self.folder / "target/debug", wrong)
            self.assertEqual((code, self.files()), (2, before))
            self.assertIn(word, text)
        self.assertEqual(self.delete()[0], 2)
        self.assertEqual(self.delete("--from", self.put("empty.txt", "# nothing\n"))[0], 2)

    def test_a_part_in_use_is_skipped_and_the_others_go(self):
        self.make("a/target")
        self.make("b/target")
        busy = output.extended(self.folder / "b/target/debug")
        with mock.patch.object(output, "in_use", lambda part: "Cargo is working in it" if part.path == busy else None):
            code, text = self.delete(self.folder / "a/target/debug", self.folder / "b/target/debug")
        self.assertEqual(code, 1, text)
        self.assertIn("SKIPPED: Cargo is working in it", text)
        self.assertEqual(self.left("a/target/debug"), [])
        self.assertTrue((self.folder / "b/target/debug/planner.d").exists())

    def test_a_part_and_its_incremental_folder_are_one(self):
        self.make()
        code, text = self.delete(self.folder / "target/debug/incremental", self.folder / "target/debug")
        self.assertEqual(code, 0, text)
        self.assertIn("DELETING 7 KB in 1 folder ", text)

    def test_a_program_that_starts_after_the_review(self):
        self.make()
        before, real, times = self.files(), output.Reader.read, []

        def read(reader, part):
            times.append(part)
            content = real(reader, part)
            content.problems += ["a program is running from it: planner"] if len(times) == 2 else []
            return content

        with mock.patch.object(output.Reader, "read", read):
            code, text = self.delete(self.folder / "target/debug")
        self.assertEqual((code, self.files()), (1, before), text)
        self.assertIn("a program is running from it", text.split("Skipped:")[1])

    def test_the_progress_adds_up_whatever_stays(self):
        for name in ("a", "b", "c", "d"):
            self.make(f"{name}/target")
        self.put("b/target/debug/deps/results.sqlite", "mine")
        paths = [output.extended(self.folder / name / "target/debug") for name in ("a", "b", "c", "d")]
        parts = [output.find_part(path) for path in paths]
        work = clean_builds.Deletion([(p, output.Reader().read(p)) for p in parts], clean_builds.Screen(io.StringIO()), After())
        real_hold, real_remove, left = output.Hold.__enter__, clean_builds.Folder.remove, {}

        def hold(this):
            if this.paths[0].startswith(paths[2]):
                raise output.InUse("Cargo is working in it")
            return real_hold(this)

        def remove(this, name, *more):
            return "Input/output error" if this.path.startswith(paths[3]) and name == "query-cache.bin" else real_remove(this, name, *more)

        with mock.patch.object(output.Hold, "__enter__", hold), mock.patch.object(clean_builds.Folder, "remove", remove):
            work.run(left)
        self.assertEqual(list(left), [paths[2]])
        self.assertEqual(len(work.failed), 1)
        self.assertEqual(work.progress.files_done, work.progress.files)
        self.assertEqual(work.progress.size_done, work.progress.size)

    def test_a_build_that_starts_after_the_review(self):
        self.make()
        before = self.files()
        with mock.patch.object(output.Hold, "__enter__", side_effect=output.InUse("Cargo is working in it")), \
                mock.patch.object(output, "in_use", return_value=None):
            code, text = self.delete(self.folder / "target/debug")
        self.assertEqual((code, self.files()), (1, before), text)
        self.assertIn("Cargo is working in it", text.split("Skipped:")[1])

    def test_a_file_that_cannot_be_deleted(self):
        self.make()
        real = os.unlink

        def unlink(path, **options):
            if str(path).endswith("query-cache.bin"):
                raise OSError(5, "Input/output error")
            real(path, **options)

        with mock.patch.object(clean_builds.os, "unlink", unlink):
            code, text = self.delete(self.folder / "target/debug")
        self.assertEqual(code, 1, text)
        self.assertIn("NOT DELETED: Input/output error", text)
        left = sorted(p.name for p in (self.folder / "target/debug").rglob("*") if p.is_file())
        self.assertEqual(left, [".cargo-artifact-lock", ".cargo-build-lock", ".cargo-lock", "query-cache.bin"])

    def test_read_only_files_and_folders(self):
        self.make()
        out = self.folder / "target/debug/build/planner/0123456789abcdef/out"
        self.put(f"{out}/made/readonly.txt", "x").chmod(0o444)
        (out / "made").chmod(0o555)
        self.addCleanup(lambda: (out / "made").exists() and (out / "made").chmod(0o755))
        code, text = self.delete(self.folder / "target/debug")
        self.assertEqual((code, self.left()), (0, []), text)

    def test_a_source_file_with_a_second_name_in_the_build_folder(self):
        self.make()
        manifest = self.put("Cargo.toml", "[package]\n")
        inside = self.folder / "target/debug/build/planner/0123456789abcdef/out/Cargo.toml"
        for read_only in (False, True):
            with self.subTest(read_only=read_only):
                inside.parent.mkdir(parents=True, exist_ok=True)
                os.link(manifest, inside)
                manifest.chmod(0o444 if read_only else 0o644)
                self.addCleanup(manifest.chmod, 0o644)
                mode = manifest.stat().st_mode
                code, text = self.delete(self.folder / "target/debug")
                self.assertEqual((manifest.read_text(), manifest.stat().st_mode), ("[package]\n", mode))
                if read_only and WINDOWS:
                    self.assertEqual((code, inside.exists()), (1, True))
                    self.assertIn("it is read-only, and the same file has another name outside this folder", text)
                else:
                    self.assertEqual((code, inside.exists()), (0, False), text)
                    self.make()

    def test_a_link_goes_without_the_folder_it_leads_to(self):
        self.make()
        self.put("far/mine.txt", "mine")
        link = self.folder / "target/debug/build/planner/0123456789abcdef/out/far"
        if WINDOWS:
            import _winapi
            _winapi.CreateJunction(str(self.folder / "far"), str(link))
        else:
            link.symlink_to(self.folder / "far")
        code, text = self.delete(self.folder / "target/debug")
        self.assertEqual((code, os.path.lexists(link)), (0, False), text)
        self.assertEqual((self.folder / "far/mine.txt").read_text(), "mine")

    def test_long_and_odd_names(self):
        self.make()
        out = output.extended(self.folder / "target/debug/build/planner/0123456789abcdef/out")
        deep = os.path.join(out, *["a folder with a long name [1] & more"] * 9)
        os.makedirs(deep)
        with open(os.path.join(deep, "Grüße, 世界 (1).txt"), "w") as file:
            file.write("x")
        self.assertGreater(len(deep), 330)
        code, text = self.delete(self.folder / "target/debug")
        self.assertEqual((code, self.left()), (0, []), text)
        self.assertIn("Grüße, 世界 (1).txt", text)

    def test_more_than_two_gigabytes(self):
        self.make()
        with open(self.folder / "target/debug/incremental/planner-1a2b/s-1/big.bin", "wb") as file:
            if WINDOWS:
                import msvcrt
                import ctypes
                done = ctypes.c_ulong()
                ctypes.windll.kernel32.DeviceIoControl(ctypes.c_void_p(msvcrt.get_osfhandle(file.fileno())), 0x900C4, None, 0,
                                                       None, 0, ctypes.byref(done), None)  # a sparse file takes no space
            file.truncate(3 << 30)
        self.assertIn("3.0 GB", self.list("."))
        code, text = self.delete(self.folder / "target/debug")
        self.assertEqual(code, 0, text)
        self.assertIn("3.0 GB came back", text)

    def test_where_nobody_can_press_a_key(self):
        self.make()
        before = self.files()
        for given in (None, b"yes\n"):
            code, text = self.run_script("clean_builds.py", "delete", "target/debug", stdin=given)
            self.assertEqual((code, self.files()), (2, before), text)
            self.assertIn("no key press can reach the script here", text)
        with open(os.devnull, "rb") as nothing:
            done = subprocess.run([sys.executable, "-B", str(SCRIPTS / "clean_builds.py"), "delete", "target/debug"], cwd=self.folder,
                                  stdin=nothing, capture_output=True, creationflags=HIDDEN)
        self.assertEqual((done.returncode, self.files()), (2, before))


class Terminals(Case):
    """In a real terminal, with real keys."""

    FILES = 1500

    def start(self, *arguments, pause=0.002, env=None):
        self.make("target")
        for i in range(self.FILES):
            self.put(f"target/debug/incremental/planner-1a2b/s-1/part-{i:04}.bin", "x")
        command = [sys.executable, "-X", "utf8", "-B", "-c", SLOW.format(scripts=str(SCRIPTS), pause=pause), "delete",
                   str(self.folder / "target/debug"), *arguments]
        terminal = Terminal(command, self.folder, env)
        self.addCleanup(terminal.close)
        return terminal

    def gone(self, before):
        return set(before) - {p.relative_to(self.folder).as_posix() for p in self.folder.rglob("*")}

    def assert_stopped(self, press, why):
        terminal = self.start(pause=0.004)
        before = {p.relative_to(self.folder).as_posix() for p in self.folder.rglob("*")}
        terminal.wait_for("part-0100.bin" if not WINDOWS else "DELETING")
        press(terminal)
        code = terminal.wait()
        self.assertEqual(code, 3)
        gone = self.gone(before)
        self.assertGreater(len(before), len(gone) + 100)
        if not WINDOWS:  # a Windows console is gone with its last program, and its text with it
            text = "\n".join(terminal.lines())
            self.assertIn(f"STOPPED: {why}", text)
            self.assertEqual(set(self.named(text)), gone)

    def test_a_key(self):
        self.assert_stopped(lambda t: t.press(), "a key was pressed")

    def test_control_c(self):
        self.assert_stopped(lambda t: t.interrupt(), "Ctrl+C was pressed")

    @unittest.skipIf(WINDOWS, "Windows has no jobs in the background")
    def test_a_job_in_the_background_gets_no_keys_and_refuses(self):
        self.make()
        before = self.files()
        run = ("import os, subprocess, sys; sys.exit(subprocess.run([sys.executable, '-B', *sys.argv[1:]], preexec_fn=os.setpgrp, "
               "timeout=20).returncode)")
        terminal = Terminal([sys.executable, "-c", run, str(SCRIPTS / "clean_builds.py"), "delete", str(self.folder / "target/debug")],
                            self.folder)
        self.addCleanup(terminal.close)
        self.assertEqual((terminal.wait(), self.files()), (2, before))

    @unittest.skipIf(WINDOWS, "Windows has no Ctrl+Z")
    def test_control_z_stops_instead_of_pausing(self):
        self.assert_stopped(lambda t: t.press("\x1a"), "Ctrl+Z was pressed")

    BAR = r"\[=*>\.*\] +(\d+)%  [\d,]+ of [\d,]+ items  .*any key stops"

    @unittest.skipIf(WINDOWS, "a Windows console shows only its screen, which the next test looks at")
    def test_each_write_ends_with_the_progress_line(self):
        terminal = self.start(pause=0.0005)
        items = sum(p.name not in output.LOCKS for p in (self.folder / "target/debug").rglob("*"))
        self.assertEqual(terminal.wait(), 0)
        writes = terminal.output.decode().split("DELETING")[1].split("\r\x1b[K")[2:]
        names, shares = [], []
        for write in writes[:-1]:
            name, bar = write.split("\r\n")
            plain = re.sub(r"\x1b\[\d*m", "", bar)
            names.append(os.path.relpath(name, self.folder))
            self.assertLess(len(plain), COLUMNS)
            if "finished" not in plain:
                self.assertRegex(plain, f"^{self.BAR}$")
            shares.append(int(re.search(r"(\d+)%", plain)[1]))
        self.assertEqual(len(names), items, f"the output ends with {terminal.output[-300:]}")
        self.assertEqual(shares, sorted(shares))
        self.assertRegex(writes[-1], rf"^(\x1b\[36m)?\[=+\] 100%  {items:,} of {items:,} items  finished")

    @unittest.skipUnless(WINDOWS, "the test above looks at every write")
    def test_the_progress_line_is_the_last_line_of_the_screen(self):
        terminal = self.start()
        terminal.wait_for("DELETING")
        looks, shares = 0, []
        while not terminal.ended():
            lines = terminal.lines()
            if not lines or not any(line.startswith("DELETING") for line in lines) or "finished" in lines[-1] or not lines[-1]:
                continue
            bars = [i for i, line in enumerate(lines) if re.match(r"\[=*>?\.*\] ", line)]
            if any("came back" in line or line.startswith("DONE") for line in lines):
                break
            self.assertEqual(bars, [len(lines) - 1], lines[-4:])
            self.assertRegex(lines[-1], f"^{self.BAR}$")
            self.assertLess(len(lines[-1]), COLUMNS)
            shares.append(int(re.search(r"(\d+)%", lines[-1])[1]))
            looks += 1
        terminal.wait()
        self.assertGreater(looks, 5)
        self.assertEqual(shares, sorted(shares))
        self.assertGreater(shares[-1], shares[0])

    def test_plain(self):
        terminal = self.start("--plain", pause=0.001)
        looks = terminal.wait_for("DELETING")
        while WINDOWS and not terminal.ended():
            looks += terminal.lines() or []
        self.assertEqual(terminal.wait(), 0)
        looks += [] if WINDOWS else terminal.lines()
        self.assertGreater(len(looks), 100)
        self.assertFalse([line for line in looks if line.startswith("[=")])

    @unittest.skipIf(WINDOWS, "a Windows console keeps no such settings")
    def test_the_terminal_gets_its_settings_back(self):
        import termios
        for end in ("run", "key"):
            with self.subTest(end):
                terminal = self.start(pause=0.0005)
                terminal.wait_for("DELETING")
                self.assertNotEqual(termios.tcgetattr(terminal.master)[3], terminal.settings[3])
                if end == "key":
                    terminal.press()
                with contextlib.suppress(termios.error):
                    while not terminal.ended():
                        after = termios.tcgetattr(terminal.master)[3]
                        time.sleep(0.002)
                    after = termios.tcgetattr(terminal.master)[3]  # Linux still knows them when the program has ended
                    self.assertEqual(after, terminal.settings[3])
                shutil.rmtree(self.folder / "target", ignore_errors=True)


class WithCargo(Case):
    def cargo(self, *arguments):
        done = subprocess.run(["cargo", *arguments], cwd=self.folder, capture_output=True, creationflags=HIDDEN,
                              env={k: v for k, v in os.environ.items() if k != "CARGO_TARGET_DIR"})
        text = (done.stdout + done.stderr).decode("utf-8", "replace")
        self.assertEqual(done.returncode, 0, text)
        return text

    @needs_cargo
    def test_after_a_stop_cargo_builds_again_what_is_missing(self):
        self.crate()
        self.put("src/main.rs", 'fn main() {\n    println!("sum {}", demo::add(1, 2));\n}\n')
        self.cargo("build")
        self.assertEqual(self.list(".").count("not made by Cargo"), 0)
        total = len(output.Reader().read(output.find_part(output.extended(self.folder / "target/debug"))).files)
        for asks in (3, 6, total // 2, total - 2, total + 4):
            with self.subTest(asks=asks):
                code, text = self.delete(self.folder / "target/debug", stop=asks)
                self.assertEqual(code, 3, text)
                self.assertIn("sum 3", self.cargo("run"))

    @needs_cargo
    def test_without_the_incremental_folder_nothing_is_built_again(self):
        self.crate()
        self.cargo("build")
        code, text = self.delete(self.folder / "target/debug/incremental")
        self.assertEqual(code, 0, text)
        self.assertNotIn("Compiling", self.cargo("build"))

    @needs_cargo
    def test_the_logs_of_our_own_scripts_while_they_run(self):
        self.crate()
        self.put("undo.json", '[{"file": "src/lib.rs", "old": "    a + b\\n", "new": "    a - b\\n"}]')
        self.cargo("build")
        inside = {k: v for k, v in os.environ.items() if k != "CARGO_TARGET_DIR"}
        for script, step, name, *arguments in ((rust_check, "run_step", "rust-check", "check"),
                                               (revert_check, "test", "revert-check", str(self.folder / "undo.json"), "--filter", "adds")):
            real, answers = getattr(script, step), []

            def during(*given, real=real, answers=answers, name=name):
                answers.append(self.delete(self.folder / "target" / name))
                return real(*given)
            with (self.subTest(name), mock.patch.object(script, step, during), mock.patch.dict(os.environ, inside, clear=True),
                  contextlib.redirect_stdout(io.StringIO()) as said):
                self.assertEqual(script.check([*arguments, "--project", str(self.folder)]), 0, said.getvalue())
                self.assertTrue(answers)
                for code, text in answers:
                    self.assertEqual(code, 1, text)
                    self.assertIn("SKIPPED: a check writes its logs there now", text)
                self.assertEqual(self.delete(self.folder / "target" / name)[0], 0)

    def start_cargo(self, *arguments):
        started = subprocess.Popen(["cargo", *arguments], cwd=self.folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                   creationflags=HIDDEN, env={k: v for k, v in os.environ.items() if k != "CARGO_TARGET_DIR"})
        self.addCleanup(started.stdout.close)
        return started

    @needs_cargo
    def test_a_build_that_runs_now(self):
        self.crate(more='build = "build.rs"\n')
        self.put("build.rs", 'fn main() {\n    std::fs::write("started", "").unwrap();\n    while !std::path::Path::new("go").exists() {\n'
                             "        std::thread::sleep(std::time::Duration::from_millis(20));\n    }\n}\n")
        building = self.start_cargo("build")
        try:
            end = time.monotonic() + 60
            while not (self.folder / "started").exists() and time.monotonic() < end:
                time.sleep(0.05)
            before = {str(p) for p in self.folder.rglob("*")}
            self.assertIn("cannot go now: Cargo is working in it", self.list("."))
            code, text = self.delete(self.folder / "target/debug")
            self.assertEqual(code, 1, text)
            self.assertIn("SKIPPED: Cargo is working in it", text)
            self.assertLessEqual(before, {str(p) for p in self.folder.rglob("*")})
        finally:
            self.put("go", "")
            said = building.communicate(timeout=60)[0].decode("utf-8", "replace")
        self.assertEqual(building.returncode, 0, said)
        self.assertEqual(self.delete(self.folder / "target/debug")[0], 0)

    @needs_cargo
    def test_a_build_that_starts_meanwhile_waits(self):
        self.crate()
        self.cargo("build")
        self.put("src/lib.rs", "pub fn changed() {}\n")
        with output.Hold(output.find_part(output.extended(self.folder / "target/debug"))):
            building = self.start_cargo("build")
            first = building.stdout.readline().decode()
            time.sleep(0.3)
            self.assertIsNone(building.poll())
        rest = building.communicate(timeout=60)[0].decode("utf-8", "replace")
        self.assertIn("waiting for file lock", first)
        self.assertEqual(building.returncode, 0, rest)

    @needs_cargo
    def test_a_build_that_waits_for_the_deletion_and_the_next_one(self):
        self.crate()
        self.cargo("build")
        self.put("src/lib.rs", "pub fn changed() {}\n")
        lock, real, waiting = self.folder / "target/debug/.cargo-lock", clean_builds.Folder.remove, []
        before = lock.stat().st_ino

        def remove(*arguments):
            if not waiting:
                waiting.append(self.start_cargo("build"))
                self.assertIn(b"waiting for file lock", waiting[0].stdout.readline())
            return real(*arguments)
        with mock.patch.object(clean_builds.Folder, "remove", remove):
            code, text = self.delete(self.folder / "target/debug")
        self.assertEqual(code, 0, text)
        said = waiting[0].communicate(timeout=60)[0].decode("utf-8", "replace")
        self.assertEqual((waiting[0].returncode, lock.stat().st_ino), (0, before), said)
        self.assertNotIn("Compiling", self.cargo("build"))

    @needs_cargo
    def test_a_whole_profile(self):
        self.crate()
        self.cargo("build")
        self.cargo("build", "--release")
        code, text = self.delete(self.folder / "target/debug")
        self.assertEqual((code, self.left()), (0, []), text)
        self.assertNotIn("Compiling", self.cargo("build", "--release"))
        self.assertEqual((self.delete(self.folder / "target/release")[0], self.left("target/release")), (0, []))
        self.assertIn("Compiling", self.cargo("build"))


class Words(unittest.TestCase):
    def test_the_free_space_of_a_drive_that_is_gone(self):
        with mock.patch.object(clean_builds.os.path, "isdir", return_value=False), \
                mock.patch.object(clean_builds.shutil, "disk_usage", side_effect=OSError("gone")):
            self.assertEqual(clean_builds.drives([str(Path.cwd())]), {})

    @unittest.skipIf(WINDOWS, "Linux and macOS")
    def test_a_terminal_that_is_not_ours(self):
        with mock.patch.object(live_terminal, "is_terminal", return_value=True), mock.patch.object(live_terminal.sys, "stdin"), \
                mock.patch.object(live_terminal.os, "tcgetpgrp", side_effect=OSError(25, "Inappropriate ioctl")):
            self.assertFalse(live_terminal.Stop.possible())

    def test_names_in_the_status_line(self):
        shown = io.StringIO()
        screen = clean_builds.Screen(shown)
        screen.live = True
        screen.status("searching  /home/me/a\x1b[2Jb")
        self.assertEqual(shown.getvalue(), "\r\x1b[Ksearching  /home/me/a\\x1b[2Jb")

    @unittest.skipUnless(os.path.isdir("/proc/self/fd"), "Linux")
    def test_the_terminals_of_these_tests_are_closed(self):
        before = len(os.listdir("/proc/self/fd"))
        for command in (["true"], ["sleep", "30"]):
            terminal = Terminal(command, "/")
            time.sleep(0.1)
            terminal.close()
            terminal.close()
            self.assertFalse(terminal.reader.is_alive())
        self.assertEqual(len(os.listdir("/proc/self/fd")), before)

    def test_sizes(self):
        for size, text in ((0, "0 KB"), (1, "1 KB"), (1 << 20, "1.0 MB"), (3 << 30, "3.0 GB"), (1234 << 30, "1,234.0 GB")):
            self.assertEqual(size_text(size), text)

    def test_the_progress_line_fits_and_ends_at_a_hundred(self):
        progress = Progress(15001, 5 << 30, 2)
        progress.files_done, progress.part = 7500, 1
        self.assertEqual(progress.line(200), "[===========>............]  49%  7,500 of 15,001 items  timing...  5.0 GB left  folder 1 of 2  "
                                             "any key stops")
        for width in range(32, 130):
            self.assertLessEqual(len(progress.line(width)), width)
        progress.files_done = 15000
        self.assertIn(" 99%", progress.line(200))
        progress.files_done = 15001
        self.assertEqual(progress.line(200), "[========================] 100%  15,001 of 15,001 items  finished")

    def test_control_characters_in_names(self):
        self.assertEqual(printable("a\x1b[2Jb\udc80"), "a\\x1b[2Jb\\udc80")
        self.assertEqual(printable("Grüße 世界"), "Grüße 世界")


if __name__ == "__main__":
    unittest.main()
