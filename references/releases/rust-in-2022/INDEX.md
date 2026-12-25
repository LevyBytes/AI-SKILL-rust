# Rust releases of 2022

- Open when checking what Rust 1.66.0 changed: allow transmutes between the same type differing only in lifetimes; `proc_macro::Span::source_text`; added `cargo remove` to remove dependencies from Cargo.toml. [Rust 1.66.0 (2022-12-15)](rust-1-66-0-release.md).
- Open when checking what Rust 1.65.0 changed: error on `as` casts of enums with `#[non_exhaustive]` variants; `std::backtrace::Backtrace`; apply GitHub fast path even for partial hashes. [Rust 1.65.0 (2022-11-03)](rust-1-65-0-release.md).
- Open when checking the soundness fix for `impl Trait` return types, or Windows overlapped I/O, in Rust 1.62.1. [Rust 1.62.1 (2022-07-19)](rust-1-62-1-release.md).
- Open when checking what Rust 1.62.0 changed: stabilize `#[derive(Default)]` on enums with a `#[default]` variant; `bool::then_some`; Windows: Use a pipe relay for chaining pipes. [Rust 1.62.0 (2022-06-30)](rust-1-62-0-release.md).
- Open when checking what Rust 1.61.0 changed: `const fn` signatures can now include generic trait bounds; `Pin::static_mut`; `ManuallyDrop<T>` is now documented to have the same layout as `T`. [Rust 1.61.0 (2022-05-19)](rust-1-61-0-release.md).
- Open when checking what Rust 1.60.0 changed: stabilize `#[cfg(panic = "...")]` for either `"unwind"` or `"abort"`; `Arc::new_cyclic`; port cargo from `toml-rs` to `toml_edit`. [Rust 1.60.0 (2022-04-07)](rust-1-60-0-release.md).
- Open when checking the race condition fixed in `std::fs::remove_dir_all` (CVE-2022-21658). [Rust 1.58.1 (2022-01-20)](rust-1-58-1-release.md).
- Open when checking what Rust 1.58.0 changed: format strings can now capture arguments simply by writing `{ident}` in the string; `Metadata::is_symlink`; add --message-format for install command. [Rust 1.58.0 (2022-01-13)](rust-1-58-0-release.md).

## Rust 1.64.0

- Open when checking whether language rules or `rustc` changed in Rust 1.64.0: unions with mutable references or tuples of allowed types are now allowed; add Nintendo Switch as tier 3 target; stop keeping metadata in memory before writing it to disk. [Rust 1.64.0 (2022-09-22): Language, Compiler and Internal Changes](rust-1-64-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.64.0: remove restrictions on compare-exchange memory ordering; `future::IntoFuture`; you can now `write!` or `writeln!` into an `OsString`: Implement `fmt::Write` for `OsString`. [Rust 1.64.0 (2022-09-22): Libraries and Stabilized APIs](rust-1-64-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.64.0 changed for Cargo and other tools: the `--jobs` argument can now take a negative number to count backwards from the max CPUs; the `rust-analyzer` rustup component is now available on the stable channel. [Rust 1.64.0 (2022-09-22): Cargo and Misc](rust-1-64-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.64.0 breaks a build, adds warnings or changes behavior: network primitives are now implemented with the ideal Rust layout, not the C system layout; add assertion that `transmute_copy`'s `U` is not larger than `T`. [Rust 1.64.0 (2022-09-22): Compatibility Notes](rust-1-64-0-compatibility-notes.md).

## Rust 1.63.0

- Open when checking whether language rules or `rustc` changed in Rust 1.63.0: remove migrate borrowck mode for pre-NLL errors; add Apple WatchOS compile targets*; prepare Rust for LLVM opaque pointers. [Rust 1.63.0 (2022-08-11): Language, Compiler and Internal Changes](rust-1-63-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.63.0: implement `Copy`, `Clone`, `PartialEq` and `Eq` for `core::fmt::Alignment`; `array::from_fn`; extend `ptr::null` and `null_mut` to all thin (including extern) types. [Rust 1.63.0 (2022-08-11): Libraries and Stabilized APIs](rust-1-63-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.63.0 changed for Cargo: stabilize the `--config path` command-line argument; expose rust-version in the environment as `CARGO_PKG_RUST_VERSION`. [Rust 1.63.0 (2022-08-11): Cargo](rust-1-63-0-cargo.md).
- Open when an upgrade to Rust 1.63.0 breaks a build, adds warnings or changes behavior: rounding is now used when converting a float to a `Duration`. [Rust 1.63.0 (2022-08-11): Compatibility Notes](rust-1-63-0-compatibility-notes.md).

## Rust 1.59.0

- Open when checking whether language rules or `rustc` changed in Rust 1.59.0: stabilize destructuring assignment; stabilize new symbol mangling format, leaving it opt-in (-Csymbol-mangling-version=v0); fix many cases of normalization-related ICEs. [Rust 1.59.0 (2022-02-24): Language, Compiler and Internal Changes](rust-1-59-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.59.0: remove unnecessary bounds for some Hash{Map,Set} methods; `std::thread::available_parallelism`; `Result::copied`. [Rust 1.59.0 (2022-02-24): Libraries and Stabilized APIs](rust-1-59-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.59.0 changed for Cargo: stabilize the `strip` profile option; stabilize future-incompat-report; support abbreviating `--release` as `-r`. [Rust 1.59.0 (2022-02-24): Cargo](rust-1-59-0-cargo.md).
- Open when an upgrade to Rust 1.59.0 breaks a build, adds warnings or changes behavior: refactor weak symbols in std::sys::unix; deprecate crate_type and crate_name nested inside `#![cfg_attr]`; remove effect of `#[no_link]` attribute on name resolution. [Rust 1.59.0 (2022-02-24): Compatibility Notes](rust-1-59-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
