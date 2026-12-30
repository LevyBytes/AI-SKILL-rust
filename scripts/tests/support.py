"""Throwaway crates and script runs for the tests. The crates have no dependencies, so cargo needs no network."""
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import project_hold  # noqa: E402

needs_cargo = unittest.skipUnless(shutil.which("cargo"), "cargo is not on PATH")
PACKAGE = '[package]\nname = "{name}"\nversion = "{version}"\nedition = "2021"\n'
GOOD = "pub fn add(a: i32, b: i32) -> i32 {\n    a + b\n}\n"
TEST = ("\n#[cfg(test)]\nmod tests {\n    use super::*;\n\n    #[test]\n    fn adds() {\n"
        "        assert_eq!(add(1, 2), 3);\n    }\n}\n")


def package(name, version="0.1.0", more=""):
    return PACKAGE.format(name=name, version=version) + more


CHECK = """import pathlib, sys
sys.path.insert(0, sys.argv[1])
import project_hold
project_hold.time.strftime = lambda *_: "20200101-000000"
with project_hold.log_folder(pathlib.Path(sys.argv[2])) as logs:
    (logs / "1-fmt.log").write_text("the output so far")
    print(logs, flush=True)
    sys.stdin.read()
"""


class Folder(unittest.TestCase):
    """A test with a folder of its own, removed afterwards."""

    def setUp(self):
        self.folder = Path(tempfile.mkdtemp(prefix="rust-scripts-")).resolve()
        self.addCleanup(shutil.rmtree, self.folder, ignore_errors=True)
        ended = mock.patch.object(project_hold, "STARTING", 0, create=True)  # a check that has ended is not taken for one that begins
        ended.start()
        self.addCleanup(ended.stop)

    def put(self, name, text):
        path = self.folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text if isinstance(text, bytes) else text.encode())
        return path

    def crate(self, lib=GOOD + TEST, more=""):
        self.put("Cargo.toml", package("demo", more=more))
        self.put("src/lib.rs", lib)

    def start_check(self, name):
        """A script that writes its logs below the folder `name`, and does not end by itself. Returns it and its log folder."""
        check = subprocess.Popen([sys.executable, "-B", "-c", CHECK, SCRIPTS, self.folder / name], stdin=subprocess.PIPE,
                                 stdout=subprocess.PIPE, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        self.addCleanup(check.communicate)
        return check, Path(check.stdout.readline().decode().strip())

    def kill_check(self, check, logs):
        """Kill it, and wait until the system has freed its lock, which can take Windows a moment."""
        check.kill()
        check.wait()
        end = time.monotonic() + 10
        while project_hold.is_running(logs) and time.monotonic() < end:
            time.sleep(0.02)

    def run_script(self, name, *arguments, stdin=None, env=None):
        """Exit status and output of a script, run as a user runs it, from the test's folder."""
        clean = {k: v for k, v in os.environ.items() if k not in ("CARGO_TARGET_DIR", "RUSTFLAGS", "CARGO_BUILD_TARGET")}
        command = [sys.executable, "-B", str(SCRIPTS / name), *map(str, arguments)]
        done = subprocess.run(command, cwd=self.folder, input=stdin, capture_output=True, env={**clean, **(env or {})},
                              creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0), timeout=300)
        return done.returncode, (done.stdout + done.stderr).decode("utf-8", "replace").replace("\r\n", "\n")
