"""Tests for build_output.py: which folders are Rust build output, what their parts are, and what must stay."""
import os
import shutil
import subprocess
import sys
import textwrap
import time
import unittest
from pathlib import Path

from made_builds import TAG, Builds
from support import SCRIPTS

import build_output as output

WINDOWS = os.name == "nt"
HIDDEN = getattr(subprocess, "CREATE_NO_WINDOW", 0)


class Case(Builds):
    def found(self, folder=None, **options):
        return sorted(Path(output.shown(p)).relative_to(self.folder).as_posix()
                      for p in output.search(output.extended(folder or self.folder), **options))

    def parts(self, build):
        return {p.name: p for p in output.look_into(output.extended(build))[0]}

    def read(self, build, part="debug"):
        return output.Reader(running=output.running_programs()).read(self.parts(build)[part])

    def names(self, paths, base):
        return sorted(Path(output.shown(p)).relative_to(base).as_posix() for p in paths)


class Finding(Case):
    def test_both_layouts_and_any_name(self):
        self.make("one/target")
        self.make("two/build", old=True)
        self.make("three/p9274-9be3134a", profiles=("ci", "x86_64-unknown-linux-gnu/release"))
        self.assertEqual(self.found(), ["one/target", "three/p9274-9be3134a", "two/build"])

    def test_a_folder_that_was_there_before_the_first_build_has_no_tag(self):
        self.make("made-before", tag=False)
        self.assertEqual(self.found(), ["made-before"])

    def test_separate_folders_for_finished_and_intermediate_files(self):
        self.make("finished", info=False)
        self.make("between")
        for name in ("finished/debug/.cargo-build-lock", "between/debug/.cargo-lock", "between/debug/.cargo-artifact-lock"):
            (self.folder / name).unlink()
        self.assertEqual(self.found(), ["between", "finished"])

    def test_a_tag_that_only_a_target_triple_lies_below(self):
        self.make("target", profiles=("wasm32-unknown-unknown/release",), info=False)
        self.assertEqual(self.found(), ["target"])

    def test_not_download_caches_and_folders_with_the_usual_names(self):
        for name in ("cargo-home/registry", "cargo-home/git", "models/.cache"):
            self.put(f"{name}/CACHEDIR.TAG", TAG)
            self.put(f"{name}/src/thing/Cargo.toml", "")
        self.put("target/debug/notes.txt", "mine")
        self.put("build/debug/deps/notes.txt", "mine")
        self.put("tagged/CACHEDIR.TAG", TAG)
        self.put("tagged/debug/notes.txt", "mine")
        self.put("strange/CACHEDIR.TAG", "something else")
        self.put("strange/debug/.cargo-lock", "")
        self.assertEqual(self.found(), [])

    def test_a_build_folder_in_another_one(self):
        self.make("target")
        self.make("target/ci-windows", profiles=("release",))
        self.make("target/notes/deep/llvm-cov-target")
        self.assertEqual(self.found(), ["target", "target/ci-windows", "target/notes/deep/llvm-cov-target"])
        self.assertNotIn("ci-windows/release", self.parts(self.folder / "target"))

    def test_excluded_and_skipped_folders(self):
        for name in ("a/target", "b/target", ".git/target", "node_modules/x/target"):
            self.make(name)
        self.assertEqual(self.found(excluded=[output.extended(self.folder / "b")]), ["a/target"])
        self.make("b2/target")
        for place, expected in (("b", []), ("b/target", []), ("b2", ["b2/target"])):  # as when cargo names a folder below
            self.assertEqual(self.found(self.folder / place, excluded=[output.extended(self.folder / "b")]), expected, place)

    def test_links_are_not_followed(self):
        self.make("far/target")
        (self.folder / "near").mkdir()
        self.link(self.folder / "near/away", self.folder / "far")
        self.assertEqual(self.found(self.folder / "near"), [])
        build = self.make("near/target")
        self.link(build / "away", self.folder / "far")
        self.assertEqual(self.found(self.folder / "near"), ["near/target"])
        self.assertLess(output.size_of(output.extended(self.folder / "near")), 2 * output.size_of(output.extended(self.folder / "far")))

    def link(self, link, folder):
        if WINDOWS:
            import _winapi
            _winapi.CreateJunction(str(folder), str(link))
        else:
            link.symlink_to(folder, target_is_directory=True)


class Parts(Case):
    def test_names_and_kinds(self):
        build = self.make(profiles=("debug", "release", "ci", "wasm32-unknown-unknown/debug"))
        for name in ("package/planner-0.1.0.crate", "cargo-timings/cargo-timing.html", "flycheck12/stdout",
                     "rust-check/20261227-081500-4312/1-fmt.log"):
            self.put(f"target/{name}", "x")
        self.put("target/criterion/report.html", "x")
        self.put("target/notes.db", "x")
        kinds = {name: part.kind for name, part in self.parts(build).items()}
        self.assertEqual(kinds, {
            "debug": "debug", "debug/incremental": "incremental", "release": "release", "release/incremental": "incremental",
            "ci": "ci", "ci/incremental": "incremental", "wasm32-unknown-unknown/debug": "debug",
            "wasm32-unknown-unknown/debug/incremental": "incremental", "doc": "doc", "tmp": "tmp", "package": "package",
            "cargo-timings": "cargo-timings", "flycheck12": "flycheck", "rust-check": "rust-check"})
        self.assertEqual(self.names(output.look_into(output.extended(build))[1], build), ["criterion", "notes.db"])

    def test_folders_of_ones_own_beside_the_build_output(self):
        build = self.make(more=())
        for name in ("doc/plan.md", "package/notes.txt", "cargo-timings/mine.txt", "rust-check/mine.txt"):
            self.put(f"target/{name}", "mine")
        self.assertEqual(sorted(self.parts(build)), ["debug", "debug/incremental"])
        self.assertEqual(self.names(output.look_into(output.extended(build))[1], build), ["cargo-timings", "doc", "package", "rust-check"])

    def test_a_project_that_builds_into_its_own_folder(self):
        build = self.make("project")
        self.put("project/Cargo.toml", "[package]\n")
        self.put("project/tmp/mine.txt", "mine")
        self.assertEqual(sorted(self.parts(build)), ["debug", "debug/incremental", "doc"])

    def test_the_empty_rest_of_a_target_triple_is_not_reported(self):
        build = self.make()
        self.put("target/aarch64-apple-darwin/CACHEDIR.TAG", TAG)
        self.assertEqual(output.look_into(output.extended(build))[1], [])

    def test_finding_a_part_by_its_path(self):
        build = self.make(profiles=("debug", "wasm32-unknown-unknown/release"))
        for name in ("debug", "debug/incremental", "wasm32-unknown-unknown/release", "wasm32-unknown-unknown/release/incremental", "doc"):
            part = output.find_part(output.extended(build / name))
            self.assertEqual((part.name, part.build), (name, output.extended(build)))
        self.make("target/ci-windows", profiles=("release",))
        self.assertEqual(output.find_part(output.extended(build / "ci-windows/release")).build, output.extended(build / "ci-windows"))
        for path in (build / "debug/build", build / "wasm32-unknown-unknown", build / "debug/planner.d", build, self.folder,
                     Path(self.folder.anchor)):
            self.assertIsNone(output.find_part(output.extended(path)), path)


class Reading(Case):
    def test_finished_files_go_and_everything_else_stays(self):
        for old in (False, True):
            with self.subTest(old=old):
                build = self.make("old" if old else "new", old=old)
                name = build.name
                for extra in ("planner.pdb", "libplanner.rlib", "libplanner.d", "planner-tool.exe", "planner-tool.d", "planner_tool.pdb"):
                    self.put(f"{name}/debug/{extra}", "x")
                (build / "debug/libplanner.rlib").chmod(0o755)  # a library is no program, whatever its access rights are
                kept = {"data.sqlite": "x" * 10, "bundle/setup.msi": "x" * 20, "planner.log": "x", "other.dll": "x", "deps.txt": "x",
                        "planner-tool/settings.json": "x", "notes.d": "x", "letters.d": "x", "letters.txt": "x"}
                for path, text in kept.items():
                    self.put(f"{name}/debug/{path}", text)
                content = self.read(build)
                self.assertEqual(self.names([p for p, _ in content.kept], build / "debug"),
                                 ["bundle", "data.sqlite", "deps.txt", "letters.d", "letters.txt", "notes.d", "other.dll", "planner-tool",
                                  "planner.log"])
                self.assertEqual(dict((os.path.basename(p), s) for p, s in content.kept)["bundle"], 20)
                going = self.names([p for p, _, _ in content.files], build / "debug")
                self.assertIn("planner_tool.pdb", going)
                self.assertFalse([p for p in going if p.split("/")[0] in ("bundle", "data.sqlite", ".cargo-lock")])
                self.assertEqual(content.programs, ["planner-tool.exe", "planner.exe"] if WINDOWS else ["planner"])

    def test_a_finished_file_without_a_d_file_is_known_by_its_other_name(self):
        build = self.make()
        (build / "debug/planner.d").unlink()
        content = self.read(build)
        self.assertEqual(content.kept, [])

    def test_a_file_with_two_names_counts_once(self):
        build = self.make()
        content = self.read(build)
        expected = 5000 + 2000 + 1 + 1 + 1 + len("planner: src/main.rs")
        self.assertEqual(content.size, expected)
        self.assertEqual((content.inner.size, len(content.inner.files)), (2000, 1))

    def test_the_incremental_folder_has_its_own_age_and_problems(self):
        build = self.make()
        self.age(build / "debug/incremental", 3)
        content = self.read(build)
        self.assertGreater(content.newest - content.inner.newest, 2 * 86400)
        for name, inner in ((build / "debug" / ("planner.exe" if WINDOWS else "planner"), 0), (build / "debug/incremental/planner-1a2b/s-1/query-cache.bin", 1)):
            content = output.Reader(running={output.identity(os.stat(name))}).read(self.parts(build)["debug"])
            self.assertEqual((bool(content.problems), len(content.inner.problems)), (True, inner), name)

    def test_the_reading_can_end_at_every_name(self):
        build = self.make()
        for i in range(300):
            self.put(f"target/debug/incremental/planner-1a2b/s-1/{i}.o", "x")
        read = []

        def step():
            read.append(None)
            if len(read) == 200:
                raise KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            output.Reader(step).read(self.parts(build)["debug"])
        self.assertEqual(len(read), 200)
        self.put("target/debug/bundle/setup.msi", "mine")
        output.Reader(step).read(self.parts(build)["debug"])
        self.assertEqual(len(read) - 200, sum(1 for _ in (build / "debug").rglob("*")), "once for each name")

    @unittest.skipIf(WINDOWS, "making a link to a file needs special rights on Windows")
    def test_a_link_to_a_file_has_no_size(self):
        build = self.make()
        before = self.read(build).size
        (build / "debug/build/planner/0123456789abcdef/out/far").symlink_to(self.put("far.bin", "x" * 9000))
        self.assertEqual(self.read(build).size, before)

    def test_a_file_that_is_also_named_outside_gives_nothing_back(self):
        build = self.make()
        manifest = self.put("Cargo.toml", "m" * 700)
        before = self.read(build).size
        inside = build / "debug/build/planner/0123456789abcdef/out/Cargo.toml"
        os.link(manifest, inside)
        content = self.read(build)
        self.assertEqual(content.size, before)
        self.assertEqual([e for p, _, e in content.files if p.endswith("Cargo.toml")], [True])

    def test_records_go_first(self):
        for old in (False, True):
            with self.subTest(old=old):
                build = self.make("old" if old else "new", old=old)
                order = ["fingerprint" in p for p, _, _ in self.read(build).files]
                self.assertEqual(order, sorted(order, reverse=True))
                self.assertEqual(sum(order), 2)

    def test_folders_come_after_the_folder_that_holds_them(self):
        build = self.make()
        folders = [p for p in self.read(build).folders]
        for i, path in enumerate(folders):
            self.assertFalse([p for p in folders[:i] if p.startswith(path + os.sep)])

    def test_every_name_that_cargo_and_the_compiler_give(self):
        mark = "0123456789abcdef"
        made = [f"deps/{n}" for n in (f"planner-{mark}.exe", f"planner-{mark}", f"libserde-{mark}.rlib", f"serde-{mark}.d", "planner.exe",
                                      "planner.pdb", "planner.dll.lib", "libplanner.rlib", "planner.0abc.1def.rcgu.o", "rustcAb12Cd/symbols.o",
                                      f"planner-{mark}.dSYM/Contents/Info.plist")]
        made += ["examples/week-plan.exe", "examples/week-plan.d", "examples/week_plan.pdb", f"examples/week_plan-{mark}.exe",
                 f"build/serde-{mark}/out/made.rs", f".fingerprint/serde-{mark}/lib-serde", "incremental/planner-1a2b/s-x-1.lock"]
        for old in (False, True):
            with self.subTest(old=old):
                build = self.make("old" if old else "new", old=old)
                self.put(f"{build.name}/debug/deps/planner.d", "x")
                for name in made:
                    self.put(f"{build.name}/debug/{name}", "x")
                content = self.read(build)
                self.assertEqual(content.kept, [])
                self.assertLess({f"{n}" for n in made}, set(self.names([p for p, _, _ in content.files], build / "debug")))

    def test_someones_files_in_the_folders_that_cargo_makes(self):
        for old in (False, True):
            with self.subTest(old=old):
                build = self.make("old" if old else "new", old=old)
                mine = ["deps/results.SQLITE", "deps/mine.rs", "deps/notes.txt", "deps/notes.d", "deps/planner.txt", "deps/data", "examples/repository",
                        "examples/week.exe", "incremental/notes.md", "incremental/planner-1a2b/notes.md", "build/notes/plan.md", "build/plan.md",
                        "build/planner/plan.md", ".fingerprint/plan.md"]
                for name in mine:
                    self.put(f"{build.name}/debug/{name}" + ("/x.txt" if name in ("deps/data", "examples/repository") else ""), "x")
                content = self.read(build)
                self.assertEqual(self.names([p for p, _ in content.kept], build / "debug"), sorted(mine))
                self.assertFalse([p for p, _, _ in content.files if any(p.endswith(m.replace("/", os.sep)) for m in mine)])
                self.assertEqual(self.names([p for p, _ in self.read(build, "debug/incremental").kept], build),
                                 ["debug/incremental/notes.md", "debug/incremental/planner-1a2b/notes.md"])

    def test_d_files_with_nearly_the_same_name_as_something_else(self):
        build = self.make()
        mine = [f"{folder}{name}" for folder in ("", "deps/", "examples/")
                for name in ("my-notes.d", "my_notes.d", "week-plan.d", "week_plan.txt", "year_plan.d", "other.dll", "other.pdb")]
        made = [f"{folder}{name}" for folder in ("", "deps/", "examples/")
                for name in ("day-plan.exe", "day-plan.d", "day_plan.pdb", "year-plan.exe", "year-plan.d")]
        for name in mine + made + ["week_plan.exe", "week_plan.d"]:
            self.put(f"target/debug/{name}", "x")
        content = self.read(build)
        self.assertEqual(self.names([p for p, _ in content.kept], build / "debug"), sorted(mine))
        self.assertLess({*made, "week_plan.exe", "week_plan.d"}, set(self.names([p for p, _, _ in content.files], build / "debug")))

    def test_a_running_program(self):
        build = self.make()
        program = build / "debug/build/planner/0123456789abcdef/out" / ("wait.exe" if WINDOWS else "wait")
        shutil.copy(shutil.which("ping" if WINDOWS else "sleep"), program)
        command = [program, "-n", "30", "127.0.0.1"] if WINDOWS else [program, "30"]
        other = self.folder / "finished" / program.name  # as Cargo names a finished program a second time
        other.parent.mkdir()
        os.link(program, other)
        command[0] = other
        running = subprocess.Popen(command, stdout=subprocess.DEVNULL, creationflags=HIDDEN)
        try:
            if not WINDOWS and not os.path.isdir("/proc/self"):
                self.skipTest("this system does not tell which programs run")
            time.sleep(0.3)
            self.assertIn("a program is running from it", self.read(build).problems[0])
        finally:
            running.kill()
            running.wait()
        self.assertEqual(self.read(build).problems, [])

    def test_a_folder_that_cannot_be_read(self):
        build = self.make()
        if WINDOWS or os.geteuid() == 0:
            self.skipTest("this account can read every folder")
        closed = build / "debug/build/planner"
        closed.chmod(0)
        self.addCleanup(closed.chmod, 0o755)
        self.assertIn("cannot be read", self.read(build).problems[0])


class Locks(Case):
    HOLD = textwrap.dedent("""\
        import sys
        sys.path.insert(0, sys.argv[1])
        import build_output as output
        handle = output.Hold(output.Part("", "", "", "", []))
        handle.take(sys.argv[2])
        print("held", flush=True)
        sys.stdin.read()
        """)

    def test_each_lock_that_cargo_can_hold(self):
        build = self.make()
        part = self.parts(build)["debug"]
        self.assertIsNone(output.in_use(part))
        for name in output.LOCKS:
            with self.subTest(name):
                other = subprocess.Popen([sys.executable, "-B", "-c", self.HOLD, SCRIPTS, build / "debug" / name],
                                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, creationflags=HIDDEN)
                try:
                    self.assertEqual(other.stdout.readline().strip(), b"held")
                    self.assertEqual(output.in_use(part), "Cargo is working in it")
                    self.assertEqual(output.in_use(self.parts(build)["debug/incremental"]), "Cargo is working in it")
                    self.assertEqual(output.in_use(self.parts(build)["doc"]), "Cargo is working in it")
                finally:
                    other.communicate()
                self.assertIsNone(output.in_use(part))

    def test_a_check_that_writes_its_logs(self):
        build = self.make()
        for name in ("rust-check", "revert-check"):
            with self.subTest(name):
                self.put(f"target/{name}/20261227-081500-4312/1-fmt.log", "from before there was a lock")
                self.put(f"target/{name}/20261227-081501-4313/lock", "")
                self.put(f"target/{name}/notes.txt", "x")
                self.assertEqual(self.read(build, name).problems, [])
                check, logs = self.start_check(f"target/{name}")
                self.assertEqual(self.read(build, name).problems, [f"a check writes its logs there now: {logs}"])
                self.kill_check(check, logs)
                self.assertEqual(self.read(build, name).problems, [])

    def test_a_check_that_starts_while_its_folder_is_read(self):
        build, checks = self.make(), []
        self.put("target/rust-check/20261227-081500-4312/1-fmt.log", "x")

        def step():
            if not checks:
                checks.append(self.start_check("target/rust-check"))
        content = output.Reader(step).read(self.parts(build)["rust-check"])
        self.assertEqual(content.problems, [f"a check writes its logs there now: {checks[0][1]}"])


    def test_builds_on_the_other_side_of_wsl(self):
        for path in ("\\\\?\\UNC\\wsl.localhost\\Ubuntu\\home\\me\\target", "\\\\wsl$\\Ubuntu\\home\\me\\target"):
            self.assertEqual(bool(output.out_of_sight(path)), WINDOWS)
        self.assertIsNone(output.out_of_sight(output.extended(self.folder)))


if __name__ == "__main__":
    unittest.main()
