"""Finding a crate's source: the version comes from cargo, and nothing is written."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from support import Folder, needs_cargo, package  # noqa: E402

import crate_source  # noqa: E402

CODE = '''//! pub fn not_an_item() {}
/// pub fn in_a_comment()
pub fn free(a: &str) -> Option<u32> {
    None
}

pub struct Reader<'a, R>
where
    R: std::io::Read,
{
    pub inner: &'a R,
}

pub struct Unit;
pub struct Pair(pub u32, pub u32);

impl<'a, R: std::io::Read> Reader<'a, R> {
    pub async fn long_one(
        &self,
        first: u32, // a remark
        second: u32,
    ) -> u32 {
        0
    }
    fn hidden(&self) {}
    pub(crate) fn inside(&self) {}
}

pub trait Shape: Sized {
    fn area(&self) -> f64;
}

pub const LIMIT: usize = 4;
pub unsafe extern "C" fn raw(p: *const u8) {}
#[macro_export]
macro_rules! make {
    () => {};
}
'''


class Items(Folder):
    def names(self, private=False, pattern=None):
        self.put("src/lib.rs", CODE)
        files = crate_source.source_files(self.folder, None, None)
        found = crate_source.items(files, re.compile(pattern) if pattern else None, private)
        return [line.split(": ", 1)[1] for line in found]

    def test_public_items_with_their_owner(self):
        self.assertEqual(self.names(), [
            "pub fn free(a: &str) -> Option<u32>", "pub struct Reader<'a, R> where R: std::io::Read,", "pub struct Unit",
            "pub struct Pair(pub u32, pub u32)",
            "pub async fn long_one(&self, first: u32, second: u32) -> u32   [impl<'a, R: std::io::Read> Reader<'a, R>]",
            "pub trait Shape: Sized", "pub const LIMIT: usize = 4", 'pub unsafe extern "C" fn raw(p: *const u8)', "macro_rules! make"])

    def test_what_looks_like_an_owner_or_a_comment(self):
        self.put("src/more.rs", "impl Clone for Unit {}\nmod inner {\n    pub fn loose() {}\n}\n"
                                "impl<T> Shape for T\nwhere\n    T: Copy,\n{\n    pub fn held() {}\n}\n"
                                'pub const URL: &str = "https://example.com"; // a remark\n')
        found = crate_source.items(crate_source.source_files(self.folder, "src/more.rs", None), None, False)
        self.assertEqual([line.split(": ", 1)[1] for line in found], [
            "pub fn loose()", "pub fn held()   [impl<T> Shape for T where T: Copy,]", 'pub const URL: &str = "https://example.com"'])

    def test_only_build_folders_are_left_out(self):
        for name in ("src/target/apple.rs", "target/debug/build/out.rs", "deep/build/out.rs", ".git/x.rs"):
            self.put(name, "\n")
        self.put("deep/build/CACHEDIR.TAG", "")
        found = [name for name, _ in crate_source.source_files(self.folder, None, self.folder / "target")]
        self.assertEqual(found, ["src/target/apple.rs"])

    def test_private_items_and_a_pattern(self):
        self.assertIn("fn area(&self) -> f64   [pub trait Shape: Sized]", self.names(private=True))
        self.assertEqual(len(self.names(private=True, pattern=r"hidden|inside")), 2)


@needs_cargo
class Versions(Folder):
    def setUp(self):
        super().setUp()
        for version in ("1.0.0", "2.0.0"):
            self.put(f"dep-{version[0]}/Cargo.toml", package("the-dep", version))
            self.put(f"dep-{version[0]}/src/lib.rs", f"pub fn version_{version[0]}() {{}}\n")
        self.put("middle/Cargo.toml", package("middle", more='\n[dependencies]\nthe-dep = { path = "../dep-1" }\n'))
        self.put("middle/src/lib.rs", "")
        self.put("app/src/lib.rs", "fn own() {}\n")
        self.use('the-dep = { path = "../dep-2" }\nmiddle = { path = "../middle" }')

    def use(self, dependencies):
        self.put("app/Cargo.toml", package("app", more=f"\n[dependencies]\n{dependencies}\n\n[workspace]\n"))
        import subprocess
        subprocess.run(["cargo", "generate-lockfile", "--offline"], cwd=self.folder / "app", check=True, capture_output=True)

    def source(self, *arguments):
        return self.run_script("crate_source.py", *arguments, "--project", "app")

    def test_the_version_the_project_asks_for(self):
        lock = (self.folder / "app/Cargo.lock").read_bytes()
        status, out = self.source("the_dep", "--items")
        self.assertEqual(status, 0, out)
        self.assertIn("the-dep 2.0.0", out)
        self.assertIn("needed by app 0.1.0", out)
        self.assertIn("other versions in the project: 1.0.0", out)
        self.assertIn("pub fn version_2()", out)
        self.assertIn("version_1", self.source("the-dep@1.0.0", "version")[1])
        self.assertEqual((self.folder / "app/Cargo.lock").read_bytes(), lock)

    def test_an_unclear_name_lists_the_versions(self):
        self.put("other/Cargo.toml", package("other", more='\n[dependencies]\nthe-dep = { path = "../dep-2" }\n'))
        self.put("other/src/lib.rs", "")
        self.use('other = { path = "../other" }\nmiddle = { path = "../middle" }')
        status, out = self.source("the-dep")
        self.assertEqual(status, 2)
        self.assertIn("the-dep@1.0.0  needed by middle 0.1.0", out)
        self.assertIn("the-dep@2.0.0  needed by other 0.1.0", out)

    def test_own_crates_misses_and_bad_input(self):
        self.assertIn("fn own()", self.source("app", "--items", "--private")[1])
        self.assertEqual(self.source("the-dep", "nowhere")[0], 1)
        status, out = self.source("dep")
        self.assertEqual(status, 2)
        self.assertIn("it uses the-dep", out)
        self.assertIn("not a regular expression", self.source("the-dep", "(")[1])

    def test_no_lock_file_is_written(self):
        (self.folder / "app/Cargo.lock").unlink()
        status, out = self.source("the-dep")
        self.assertEqual(status, 2)
        self.assertIn("cargo fetch", out)
        self.assertFalse((self.folder / "app/Cargo.lock").exists())


if __name__ == "__main__":
    unittest.main()
