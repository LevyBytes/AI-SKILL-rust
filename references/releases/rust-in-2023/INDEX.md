# Rust releases of 2023

- Open when builds with Rust 1.74.0 stop with `STATUS_ACCESS_VIOLATION`, or when checking the guarantees of `std::mem::discriminant`. [Rust 1.74.1 (2023-12-07)](rust-1-74-1-release.md).
- Open when checking what Rust 1.74.0 changed: codify that `std::mem::Discriminant<T>` does not depend on any lifetimes in T; `core::num::Saturating`; in `Cargo.toml`, stabilize `[lints]`. [Rust 1.74.0 (2023-11-16)](rust-1-74-0-release.md).
- Open when checking what Rust 1.73.0 changed: uplift `clippy::fn_null_check` lint as `useless_ptr_null_checks`; unsigned `{integer}::div_ceil`; bail out an error when using `cargo::` in custom build script. [Rust 1.73.0 (2023-10-05)](rust-1-73-0-release.md).
- Open when Rust 1.72.0 compiles slower or generates worse code, or when checking what 1.72.1 repaired. [Rust 1.72.1 (2023-09-19)](rust-1-72-1-release.md).
- Open when checking what Rust 1.72.0 changed: replace const eval limit by a lint and add an exponential backoff warning; `impl<T: Send> Sync for mpsc::Sender<T>`; enable `-Zdoctest-in-workspace` by default. [Rust 1.72.0 (2023-08-24)](rust-1-72-0-release.md).
- Open when checking the fix for CVE-2023-38497, where Cargo ignored the umask while extracting dependencies. [Rust 1.71.1 (2023-08-03)](rust-1-71-1-release.md).
- Open when checking what Rust 1.69.0 changed: deriving built-in traits on packed structs works with `Copy` fields; `CStr::from_bytes_until_nul`; Cargo now suggests `cargo add` if you try to install a library crate. [Rust 1.69.0 (2023-04-20)](rust-1-69-0-release.md).
- Open when Cargo rejects GitHub's rotated RSA host key, or when checking the miscompiled Windows MSVC artifacts of Rust 1.68.0. [Rust 1.68.1 (2023-03-23) and 1.68.2 (2023-03-28)](rust-1-68-1-and-1-68-2-releases.md).
- Open when checking what Rust 1.68.0 changed: stabilize default_alloc_error_handler; `{core,std}::pin::pin!`; stabilize sparse registry support for crates.io. [Rust 1.68.0 (2023-03-09)](rust-1-68-0-release.md).
- Open when Rust 1.67.0 cannot link with thin archives, or when checking the fixes of 1.67.1. [Rust 1.67.1 (2023-02-09)](rust-1-67-1-release.md).
- Open when checking what Rust 1.67.0 changed: make `Sized` predicates coinductive, allowing cycles; `{integer}::checked_ilog`; merge `crossbeam-channel` into `std::sync::mpsc`. [Rust 1.67.0 (2023-01-26)](rust-1-67-0-release.md).
- Open when Cargo clones over SSH and host keys matter: the fix for CVE-2022-46176. [Rust 1.66.1 (2023-01-10)](rust-1-66-1-release.md).

## Rust 1.75.0

- Open when checking whether language rules or `rustc` changed in Rust 1.75.0: stabilize `async fn` and return-position `impl Trait` in traits; rework negative coherence to properly consider impls that only partly overlap; optimize `librustc_driver.so` with BOLT. [Rust 1.75.0 (2023-12-28): Language, Compiler and Internal Changes](rust-1-75-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.75.0: override `Waker::clone_from` to avoid cloning `Waker`s unnecessarily; `Atomic*::from_ptr`; implement `BufRead` for `VecDeque<u8>`. [Rust 1.75.0 (2023-12-28): Libraries and Stabilized APIs](rust-1-75-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.75.0 changed for Cargo and rustdoc: add new packages to `[workspace.members]` automatically; accept less invalid Rust in rustdoc; allow version-less `Cargo.toml` manifests. [Rust 1.75.0 (2023-12-28): Cargo and Rustdoc](rust-1-75-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.75.0 breaks a build, adds warnings or changes behavior: FreeBSD targets now require at least version 12; formally demote tier 2 MIPS targets to tier 3; make misalignment a hard error in `const` contexts. [Rust 1.75.0 (2023-12-28): Compatibility Notes](rust-1-75-0-compatibility-notes.md).

## Rust 1.71.0

- Open when checking whether language rules or `rustc` changed in Rust 1.71.0: stabilize `raw-dylib`, `link_ordinal`, `import_name_type` and `-Cdlltool`; add `--print deployment-target` flag for Apple targets; uplift `clippy::{drop,forget}_{ref,copy}` lints. [Rust 1.71.0 (2023-07-13): Language, Compiler and Internal Changes](rust-1-71-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.71.0: rework handling of recursive panics; `CStr::is_empty`; loosen `From<&[T]> for Box<[T]>` bound to `T: Clone`. [Rust 1.71.0 (2023-07-13): Libraries and Stabilized APIs](rust-1-71-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.71.0 changed for Cargo and rustdoc: allow named debuginfo options in `Cargo.toml`; add a new `rustdoc::unescaped_backticks` lint for broken inline code; add `workspace_default_members` to the output of `cargo metadata`. [Rust 1.71.0 (2023-07-13): Cargo and Rustdoc](rust-1-71-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.71.0 breaks a build, adds warnings or changes behavior: remove structural match from `TypeId`; add a `sysroot` crate to represent the standard library crates; Cargo optimizes its usage under `rustup`. [Rust 1.71.0 (2023-07-13): Compatibility Notes](rust-1-71-0-compatibility-notes.md).

## Rust 1.70.0

- Open when checking whether language rules or `rustc` changed in Rust 1.70.0: relax ordering rules for `asm!` operands; extend -Cdebuginfo with new options and named aliases; upgrade to LLVM 16. [Rust 1.70.0 (2023-06-01): Language, Compiler and Internal Changes](rust-1-70-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.70.0: document NonZeroXxx layout guarantees; `NonZero*::MIN/MAX`; Windows: make `Command` prefer non-verbatim paths. [Rust 1.70.0 (2023-06-01): Libraries and Stabilized APIs](rust-1-70-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.70.0 changed for Cargo and other tools: add `CARGO_PKG_README`; stabilize rustdoc `--test-run-directory`; make `sparse` the default protocol for crates.io. [Rust 1.70.0 (2023-06-01): Cargo and Misc](rust-1-70-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.70.0 breaks a build, adds warnings or changes behavior: prevent stable `libtest` from supporting `-Zunstable-options`; perform const and unsafe checking for expressions in `let _ = expr` position. [Rust 1.70.0 (2023-06-01): Compatibility Notes](rust-1-70-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
