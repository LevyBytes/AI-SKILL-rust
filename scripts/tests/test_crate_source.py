"""Finding a crate's source: the version comes from cargo, and nothing is written."""
import os
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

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
        return self.listed(CODE, private, pattern)

    def listed(self, code, private=False, pattern=None):
        return [line.split(": ", 1)[1] for line in self.places(code, private, pattern)]

    def places(self, code, private=False, pattern=None):
        return list(crate_source.items([("src/lib.rs", code)], re.compile(pattern) if pattern else None, private))

    def test_public_items_with_their_owner(self):
        self.assertEqual(self.names(), [
            "pub fn free(a: &str) -> Option<u32>", "pub struct Reader<'a, R> where R: std::io::Read", "pub struct Unit",
            "pub struct Pair(pub u32, pub u32)",
            "pub async fn long_one(&self, first: u32, second: u32) -> u32   [impl<'a, R: std::io::Read> Reader<'a, R>]",
            "pub trait Shape: Sized", "fn area(&self) -> f64   [pub trait Shape: Sized]", "pub const LIMIT: usize = 4",
            'pub unsafe extern "C" fn raw(p: *const u8)', "macro_rules! make"])

    def test_what_looks_like_an_owner_or_a_comment(self):
        self.assertEqual(self.listed(
            "impl Clone for Unit {}\nmod inner {\n    pub fn loose() {}\n}\n"
            "impl<T> Shape for T\nwhere\n    T: Copy,\n{\n    pub fn held() {}\n}\n"
            'pub const URL: &str = "https://example.com"; // a remark\n'), [
            "pub fn loose()", "pub fn held()   [impl<T> Shape for T where T: Copy]", 'pub const URL: &str = "https://example.com"'])

    def test_owners_inside_modules(self):
        self.assertEqual(self.listed(
            "mod inner {\n    impl A {\n        pub fn new() -> Self {\n            A {}\n        }\n        pub fn old() {}\n"
            "    }\n    pub fn free() {}\n    pub(crate) fn near() {}\n}\npub fn last() {}\n"),
            ["pub fn new() -> Self   [impl A]", "pub fn old()   [impl A]", "pub fn free()", "pub fn last()"])

    def test_what_is_public(self):
        code = ("trait Hidden {\n    fn a();\n}\npub(crate) trait Near {\n    fn b();\n}\n"
                "pub trait Open {\n    type Item;\n    const N: usize = 1;\n    fn c() {\n        fn d() {}\n    }\n}\n"
                "#[macro_export]\n#[doc(hidden)]\nmacro_rules! out {\n    () => {\n        pub fn made() {}\n    };\n}\n"
                "macro_rules! own {\n    () => {};\n}\n#[cfg_attr(docs, macro_export)]\nmacro_rules! round (\n    () => { pub fn e() {} };\n);\n"
                "cfg_if! {\n    if #[cfg(unix)] {\n        #[inline] pub fn there() {}\n    }\n}\n"
                "fn body() {\n    pub struct Local;\n}\n")
        self.assertEqual(self.listed(code), [
            "pub trait Open", "type Item   [pub trait Open]", "const N: usize = 1   [pub trait Open]", "fn c()   [pub trait Open]",
            "macro_rules! out", "macro_rules! round", "pub fn there()"])
        private = self.listed(code, private=True)
        for item in ("fn a()   [trait Hidden]", "macro_rules! own", "pub struct Local", "fn d()"):
            self.assertIn(item, private)

    def test_braces_and_words_that_are_not_code(self):
        code = ("/* } /* pub fn no() {} */ } */ pub fn a(c: char) -> bool {\n    c == '{' || c == '\\'' || c == '\\u{7d}'\n}\n"
                'pub const B: &str = "}\\"{\npub fn no() {}";\npub const C: &[u8] = br#"{" pub fn no() {}"#;\n'
                "pub fn d<'a>(x: &'a [u8; 4], y: &'a str) -> [u8; 2] {\n    [x[0]; 2]\n}\n// {\npub fn e() {}\n")
        self.assertEqual([line.split(": ", 1)[0] for line in self.places(code)],
                         [f"src/lib.rs:{n}" for n in (1, 4, 6, 7, 11)])
        self.assertEqual(self.listed(code), [
            "pub fn a(c: char) -> bool", 'pub const B: &str = "}\\"{ pub fn no() {}"', 'pub const C: &[u8] = br#"{" pub fn no() {}"#',
            "pub fn d<'a>(x: &'a [u8; 4], y: &'a str) -> [u8; 2]", "pub fn e()"])
        for text in (code, "/* open", 'r#"open', '"open', "'", "}}}", "pub fn open("):
            self.assertEqual({len(part) for part in crate_source.without_noise(text)}, {len(text)})
            self.listed(text)

    def test_braces_in_generic_arguments(self):
        code = ("pub struct Buffer<const N: usize = { 1 + 2 }>;\nimpl Thing<{ N + 1 }> {\n    pub fn held() {}\n}\n"
                "pub fn give<const M: usize>() -> Pair<{ M }, { M + 1 }>\nwhere\n    Check<{ M > 1 }>: Yes,\n{\n    pub struct Local;\n}\n"
                "pub fn call(f: impl Fn(u8) -> Vec<Vec<u8>>) -> bool {\n    1 < 2\n}\npub const FEW: bool = 1 < 2;\n"
                "pub const SIZE: usize = { 3 };\npub static BITS: [u8; 1 << 2] = [0; 1 << 2];\npub type Same<T>= Pair<{ 1 }, T>;\n"
                "pub fn act() -> Act<fn(u8) -> u8, { 3 }> {}\npub static MORE: u8 = if 2 > 1 { 2 } else { 1 };\n"
                "impl<T: Into<u8>> From<T> for Thing<{ 2 }> {\n    pub fn last() {}\n}\npub fn end() {}\n")
        self.assertEqual(self.listed(code), [
            "pub struct Buffer<const N: usize = { 1 + 2 }>", "pub fn held()   [impl Thing<{ N + 1 }>]",
            "pub fn give<const M: usize>() -> Pair<{ M }, { M + 1 }> where Check<{ M > 1 }>: Yes",
            "pub fn call(f: impl Fn(u8) -> Vec<Vec<u8>>) -> bool", "pub const FEW: bool = 1 < 2", "pub const SIZE: usize",
            "pub static BITS: [u8; 1 << 2] = [0; 1 << 2]", "pub type Same<T>= Pair<{ 1 }, T>",
            "pub fn act() -> Act<fn(u8) -> u8, { 3 }>", "pub static MORE: u8 = if 2 > 1",
            "pub fn last()   [impl<T: Into<u8>> From<T> for Thing<{ 2 }>]", "pub fn end()"])

    def test_words_of_an_item_on_lines_of_their_own(self):
        code = ("pub\nfn visible() {}\npub(crate)\nfn near() {}\npub // why\nconst\n\tunsafe  fn both() {}\n"
                'pub unsafe extern\n"C"\nfn raw() {}\npub struct\nLate;\n#[macro_export]\nmacro_rules!\nout { () => {} }\npub /* a */ mod\ninner {}\n')
        self.assertEqual(self.places(code), [
            "src/lib.rs:1: pub fn visible()", "src/lib.rs:5: pub const unsafe fn both()", 'src/lib.rs:8: pub unsafe extern "C" fn raw()',
            "src/lib.rs:11: pub struct Late", "src/lib.rs:14: macro_rules! out", "src/lib.rs:16: pub mod inner"])

    def test_items_of_nightly_rust(self):
        self.assertEqual(self.listed("pub unsafe auto trait Marker {}\nauto trait Hidden {}\npub auto trait Plain {}\npub gen fn numbers() -> u32 {}\n"),
                         ["pub unsafe auto trait Marker", "pub auto trait Plain", "pub gen fn numbers() -> u32"])

    def test_exported_macros_wherever_they_stand(self):
        code = ("#[macro_export]\nmacro_rules! r#try { () => {} }\nconst _: () = {\n    #[macro_export]\n    macro_rules! in_a_const { () => {} }\n"
                "    macro_rules! hidden { () => {} }\n    pub fn local() {}\n};\nfn body() {\n    #[macro_export]\n    macro_rules! in_a_function { () => {} }\n}\n"
                "macro_rules! template {\n    () => {\n        #[macro_export]\n        macro_rules! made_later { () => {} }\n    };\n}\n"
                "pub macro newer() {\n    #[macro_export]\n    macro_rules! made_later { () => {} }\n}\npub fn r#type() {}\n")
        self.assertEqual(self.listed(code), ["macro_rules! r#try", "macro_rules! in_a_const", "macro_rules! in_a_function", "pub macro newer()", "pub fn r#type()"])
        self.assertEqual(self.listed(code, pattern="try"), ["macro_rules! r#try"])

    def test_the_exact_name_comes_first(self):
        names = {"app": "app", "direct": "foo_bar", "deeper": "foo-bar"}
        about = {"packages": [{"id": i, "name": n, "version": "1.0.0"} for i, n in names.items()], "workspace_members": ["app"],
                 "resolve": {"nodes": [{"id": "app", "deps": [{"pkg": "direct"}]}, {"id": "direct", "deps": [{"pkg": "deeper"}]},
                                       {"id": "deeper", "deps": []}]}}
        for wanted, found in (("foo-bar", "deeper"), ("foo_bar", "direct"), ("foo-bar@1.0.0", "deeper")):
            package, others = crate_source.choose(about, wanted)
            self.assertEqual((package["id"], others), (found, []))
        about["packages"].pop()
        self.assertEqual(crate_source.choose(about, "foo-bar")[0]["id"], "direct")

    def test_a_link_that_leads_to_itself(self):
        self.put("src/lib.rs", "\n")
        try:
            os.symlink("loop.rs", self.folder / "src/loop.rs")
        except OSError:
            self.skipTest("this account cannot make links")
        left_out = []
        self.assertEqual(([name for name, _ in crate_source.source_files(self.folder, None, None, left_out)], left_out), (["src/lib.rs"], []))

    def test_only_build_folders_are_left_out(self):
        for name in ("src/target/apple.rs", "target/debug/build/out.rs", "deep/build/out.rs", ".git/x.rs"):
            self.put(name, "\n")
        self.put("deep/build/CACHEDIR.TAG", "")
        found = [name for name, _ in crate_source.source_files(self.folder, None, self.folder / "target", [])]
        self.assertEqual(found, ["src/target/apple.rs"])

    def test_links_that_leave_the_crate(self):
        self.put("secret.md", "secret\n")
        self.put("crate/src/lib.rs", "\n")
        try:
            os.symlink(self.folder / "secret.md", self.folder / "crate/README.md")
            os.symlink(self.folder / "crate/src/lib.rs", self.folder / "crate/src/same.rs")
            os.symlink(self.folder / "nowhere.rs", self.folder / "crate/src/gone.rs")
            os.symlink(self.folder, self.folder / "crate/up", target_is_directory=True)
            os.symlink(self.folder / "crate/src", self.folder / "crate/again", target_is_directory=True)
        except OSError:
            self.skipTest("this account cannot make links")
        left_out = []
        found = [name for name, _ in crate_source.source_files(self.folder / "crate", None, None, left_out)]
        self.assertEqual((found, left_out), (["src/lib.rs", "src/same.rs"], ["up/", "README.md", "src/gone.rs"]))

    def test_a_folder_that_cannot_be_read_is_an_error(self):
        self.put("src/lib.rs", "\n")
        self.put("src/closed/x.rs", "\n")
        real = os.scandir

        def scandir(path="."):
            if str(path).endswith("closed"):
                raise PermissionError("closed")
            return real(path)
        with mock.patch.object(os, "scandir", scandir), self.assertRaises(PermissionError):
            list(crate_source.source_files(self.folder, None, None, []))

    def test_private_items_and_a_pattern(self):
        self.assertIn("fn hidden(&self)   [impl<'a, R: std::io::Read> Reader<'a, R>]", self.names(private=True))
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
        for order in (["the-dep", "--items", "version"], ["--items", "the-dep", "version"], ["the-dep", "--file", "src/*", "version"]):
            self.assertIn("version_2", self.source(*order)[1])
        self.assertEqual(self.source("the-dep", "--items", "nosuch")[0], 1)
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

    def test_the_usage_says_that_the_project_must_be_trusted(self):
        self.assertRegex(" ".join(self.run_script("crate_source.py", "--help")[1].split()), "only on a project that you would build")

    def test_nothing_is_written_into_the_target_folder(self):
        target = self.folder / "app/target"
        target.mkdir()
        self.assertEqual(self.source("the-dep")[0], 0)
        self.assertEqual(os.listdir(target), [])

    def test_no_lock_file_is_written(self):
        (self.folder / "app/Cargo.lock").unlink()
        status, out = self.source("the-dep")
        self.assertEqual(status, 2)
        self.assertIn("cargo fetch", out)
        self.assertFalse((self.folder / "app/Cargo.lock").exists())


if __name__ == "__main__":
    unittest.main()
