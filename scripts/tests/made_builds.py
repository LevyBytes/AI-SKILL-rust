"""Build folders as Cargo makes them, with small files in place of compiled code, for the tests that need no cargo."""
import os
from pathlib import Path

from support import Folder

TAG = "Signature: 8a477f597d28d172789f06886806bc55\n# This file is a cache directory tag created by cargo.\n"


class Builds(Folder):
    """A test with build folders in its folder."""

    def make(self, name="target", profiles=("debug",), old=False, tag=True, info=True, crate="planner", more=("doc", "tmp")):
        """A build folder. Cargo before 1.100 kept deps and .fingerprint side by side; newer ones give each unit a folder."""
        root = self.folder / name
        if tag:
            self.put(f"{name}/CACHEDIR.TAG", TAG)
        if info:
            self.put(f"{name}/.rustc_info.json", "{}")
        for profile in profiles:
            self.profile(f"{name}/{profile}", old, crate)
        if "doc" in more:
            self.put(f"{name}/doc/{crate}/index.html", "x" * 300)
            self.put(f"{name}/doc/settings.html", "x")
        if "tmp" in more:
            (root / "tmp").mkdir(exist_ok=True)
        return root

    def profile(self, name, old=False, crate="planner"):
        if "/" in name and not (self.folder / name).parent.joinpath("CACHEDIR.TAG").exists() and name.count("/") > 1:
            self.put(f"{Path(name).parent.as_posix()}/CACHEDIR.TAG", TAG)  # the folder of a target triple has a tag too
        locks = [".cargo-lock"] if old else [".cargo-lock", ".cargo-build-lock", ".cargo-artifact-lock"]
        for lock in locks:
            self.put(f"{name}/{lock}", "")
        unit = f"{name}/build/{crate}/0123456789abcdef"
        out = f"{name}/deps" if old else f"{unit}/out"
        marks = f"{name}/.fingerprint/{crate}-0123456789abcdef" if old else f"{unit}/fingerprint"
        self.put(f"{marks}/bin-{crate}", "f")
        self.put(f"{marks}/invoked.timestamp", "t")
        made = self.put(f"{out}/{crate}.exe", "p" * 5000)
        made.chmod(0o755)
        self.put(f"{out}/{crate}.d", "d")
        self.put(f"{name}/incremental/{crate}-1a2b/s-1/query-cache.bin", "i" * 2000)
        end = ".exe" if os.name == "nt" else ""
        finished = self.folder / name / f"{crate}{end}"
        finished.unlink(missing_ok=True)
        os.link(made, finished)  # the finished program is a second name of the compiled one
        self.put(f"{name}/{crate}.d", f"{crate}: src/main.rs")

    def files(self, folder=None):
        """Every file and folder below a folder, as text, with the content of each file and the time of its last write."""
        root = Path(folder or self.folder)
        return {p.relative_to(root).as_posix(): (p.lstat().st_mtime_ns, p.read_bytes()) if p.is_file() else None
                for p in root.rglob("*")}

    def age(self, folder, days):
        """Make every file look as if it was written some days ago."""
        for path in Path(folder).rglob("*"):
            if path.is_file():
                when = path.stat().st_mtime - days * 86400
                os.utime(path, (when, when))
