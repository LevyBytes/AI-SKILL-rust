# Rust releases of 2018

- Open when Rust 1.31.0 does not build for `powerpc-unknown-netbsd`, or go-to-definition in the RLS is broken. [Rust 1.31.1 (2018-12-20)](rust-1-31-1-release.md).
- Open when checking what Rust 1.31.0 changed: new lifetime elision rules now allow for eliding lifetimes in functions and impl headers; `slice::align_to`; Cargo will now download crates in parallel using HTTP/2. [Rust 1.31.0 (2018-12-06)](rust-1-31-0-release.md).
- Open when rustdoc of Rust 1.30.0 crashes with an overflow, or Cargo's progress bar misbehaves in MSYS terminals. [Rust 1.30.1 (2018-11-08)](rust-1-30-1-release.md).
- Open when checking what Rust 1.30.0 changed: procedural macros are now available; `Ipv4Addr::BROADCAST`; `cargo run` doesn't require specifying a package in workspaces. [Rust 1.30.0 (2018-10-25)](rust-1-30-0-release.md).
- Open when checking the out of bounds write fixed in `str::repeat`, or the LLVM aliasing bug worked around after Rust 1.29.0. [Rust 1.29.1 (2018-09-25) and 1.29.2 (2018-10-11)](rust-1-29-1-and-1-29-2-releases.md).
- Open when checking what Rust 1.29.0 changed: `Arc::downcast`; Cargo can silently fix some bad lockfiles; `Once::call_once` no longer requires `Once` to be `'static`. [Rust 1.29.0 (2018-09-13)](rust-1-29-0-release.md).
- Open when checking the rustdoc plugin folder vulnerability or the borrow checker soundness fixes after Rust 1.27.0. [Rust 1.27.1 (2018-07-10) and 1.27.2 (2018-07-20)](rust-1-27-1-and-1-27-2-releases.md).
- Open when checking the match ergonomics soundness fix, or `fn main() -> impl Trait` rejected after Rust 1.26.0. [Rust 1.26.1 (2018-05-29) and 1.26.2 (2018-06-05)](rust-1-26-1-and-1-26-2-releases.md).
- Open when checking what Rust 1.25.0 changed: the `#[repr(align(x))]` attribute is now stable; `Location::column`; `cargo new` no longer removes `rust` or `rs` prefixes/suffixes. [Rust 1.25.0 (2018-03-29)](rust-1-25-0-release.md).
- Open when unwinding through FFI aborts the program with Rust 1.24.0, or when checking what 1.24.1 repaired. [Rust 1.24.1 (2018-03-01)](rust-1-24-1-release.md).
- Open when checking what Rust 1.24.0 changed: `RefCell::replace`; added a `workspace.default-members` config that overrides implied `--all` in virtual workspaces; `str::find::<char>` now uses memchr. [Rust 1.24.0 (2018-02-15)](rust-1-24-0-release.md).
- Open when checking what Rust 1.23.0 changed: arbitrary `auto` traits are now permitted in trait objects; added unit test checking to `cargo check`; allow a trailing comma in `assert_eq/ne` macro. [Rust 1.23.0 (2018-01-04)](rust-1-23-0-release.md).

## Rust 1.28.0

- Open when checking whether language rules or `rustc` changed in Rust 1.28.0: the `#[repr(transparent)]` attribute is now stable; the `s` and `z` optimisation levels are now stable; the `suggestion_applicability` field in `rustc`'s json output is now stable. [Rust 1.28.0 (2018-08-02): Language, Compiler and Misc](rust-1-28-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.28.0: implemented `Default` for `&mut str`; `Iterator::step_by`; implemented `From<bool>` for all integer and unsigned number types. [Rust 1.28.0 (2018-08-02): Libraries and Stabilized APIs](rust-1-28-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.28.0 changed for Cargo. [Rust 1.28.0 (2018-08-02): Cargo](rust-1-28-0-cargo.md).
- Open when an upgrade to Rust 1.28.0 breaks a build, adds warnings or changes behavior. [Rust 1.28.0 (2018-08-02): Compatibility Notes](rust-1-28-0-compatibility-notes.md).

## Rust 1.27.0

- Open when checking whether language rules or `rustc` changed in Rust 1.27.0: removed 'proc' from the reserved keywords list; added the `armv5te-unknown-linux-musleabi` target; the dyn syntax is now available. [Rust 1.27.0 (2018-06-21): Language and Compiler](rust-1-27-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.27.0: SIMD (Single Instruction Multiple Data) on x86/x86_64 is now stable; `DoubleEndedIterator::rfind`; the generic `Rhs` type parameter on `ops::{Shl, ShlAssign, Shr}` now defaults to `Self`. [Rust 1.27.0 (2018-06-21): Libraries and Stabilized APIs](rust-1-27-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.27.0 changed for Cargo and other tools: `cargo-metadata` now includes a package's `metadata` table; added the `--target-dir` optional argument; Cargo will now cache compiler information. [Rust 1.27.0 (2018-06-21): Cargo and Misc](rust-1-27-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.27.0 breaks a build, adds warnings or changes behavior: the maximum number for `repr(align(N))` is now 2²⁹; the `.description()` method on the `std::error::Error` trait has been soft-deprecated. [Rust 1.27.0 (2018-06-21): Compatibility Notes](rust-1-27-0-compatibility-notes.md).

## Rust 1.26.0

- Open when checking whether language rules or `rustc` changed in Rust 1.26.0: the `'_` lifetime is now stable; LLD is now used as the default linker for `wasm32-unknown-unknown`; pattern matching will now automatically apply dereferences. [Rust 1.26.0 (2018-05-10): Language and Compiler](rust-1-26-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.26.0: implemented `From<u16> for usize` & `From<{u8, i16}> for isize`; `*const T::add`; implemented `Default, Hash` for `cmp::Reverse`. [Rust 1.26.0 (2018-05-10): Libraries and Stabilized APIs](rust-1-26-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.26.0 changed for Cargo and other tools: Cargo will now output path to custom commands when `-v` is passed with `--list`; the second edition of "The Rust Programming Language" book is now recommended over the first. [Rust 1.26.0 (2018-05-10): Cargo and Misc](rust-1-26-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.26.0 breaks a build, adds warnings or changes behavior: aliasing a `Fn` trait as `dyn` no longer works; deprecate `AsciiExt` trait in favor of inherent methods; `".e0"` will now no longer parse as `0.0` and will instead cause an error. [Rust 1.26.0 (2018-05-10): Compatibility Notes](rust-1-26-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
