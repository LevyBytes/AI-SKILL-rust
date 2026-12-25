# Rust releases of 2016

- Open when Rust 1.12.0 crashes with an internal compiler error, miscompiles release builds or runs out of memory while linking. [Rust 1.12.1 (2016-10-20)](rust-1-12-1-release.md).

## Rust 1.14.0

- Open when checking whether language rules, `rustc` or speed changed in Rust 1.14.0: `..` matches multiple tuple fields in enum variants, structs and tuples; mark enums with non-zero discriminant as non-zero; improve macro expansion performance. [Rust 1.14.0 (2016-12-22): Language, Compiler, Compile-time Optimizations and Misc](rust-1-14-0-language-and-compiler.md).
- Open when library behavior or trait implementations differ since Rust 1.14.0: `println!()`, with no arguments, prints newline; implement `From<Cow<str>> for String` and `From<Cow<[T]>> for Vec<T>`. [Rust 1.14.0 (2016-12-22): Libraries](rust-1-14-0-libraries.md).
- Open when checking what Rust 1.14.0 changed for Cargo and other tools: expose rustc cfg values to build scripts; rustup is the recommended Rust installation method; allow cargo to work with read-only `CARGO_HOME`. [Rust 1.14.0 (2016-12-22): Cargo and Tooling](rust-1-14-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.14.0 breaks a build, adds warnings or changes behavior: prohibit patterns in trait methods without bodies; the atomic `Ordering` enum may not be matched exhaustively; future-proofing `#[no_link]` breaks some obscure cases. [Rust 1.14.0 (2016-12-22): Compatibility Notes](rust-1-14-0-compatibility-notes.md).

## Rust 1.13.0

- Open when checking whether language rules, `rustc`, error messages or speed changed in Rust 1.13.0: stabilize the `?` operator; add the `-C link-arg` argument; replace macro backtraces with labeled local uses. [Rust 1.13.0 (2016-11-10): Language, Compiler, Diagnostics, Compile-time Optimizations and Misc](rust-1-13-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.13.0: `checked_abs`; add `assert_ne!` and `debug_assert_ne!`; `wrapping_abs`. [Rust 1.13.0 (2016-11-10): Stabilized APIs and Libraries](rust-1-13-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.13.0 changed for Cargo and other tools: fix transitive doctests when panic=abort; rustdoc: Add the `--sysroot` argument; add --all-features flag to cargo. [Rust 1.13.0 (2016-11-10): Cargo and Tooling](rust-1-13-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.13.0 breaks a build, adds warnings or changes behavior: `SipHasher` is deprecated; deny (by default) transmuting from fn item types to pointer-sized types; fix `#[derive]` for empty tuple structs/variants. [Rust 1.13.0 (2016-11-10): Compatibility Notes](rust-1-13-0-compatibility-notes.md).

## Rust 1.12.0

- Open when checking whether language rules, `rustc`, error messages or speed changed in Rust 1.12.0: `rustc` translates code to LLVM IR via its own "middle" IR (MIR); in error descriptions, references are now described in plain English, instead of as "&-ptr". [Rust 1.12.0 (2016-09-29): Highlights, Compiler, Diagnostics, Language, Performance and Misc](rust-1-12-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.12.0: `Cell::as_ptr`; the `format!` macro and friends now allow a single argument to be formatted in multiple styles; `RefCell::as_ptr`. [Rust 1.12.0 (2016-09-29): Stabilized APIs and Libraries](rust-1-12-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.12.0 changed for Cargo and other tools: support local mirrors of registries; the test runner now emits a warning when tests run over 60 seconds; add support for command aliases. [Rust 1.12.0 (2016-09-29): Cargo and Tooling](rust-1-12-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.12.0 breaks a build, adds warnings or changes behavior: the `Debug` impl for strings no longer escapes all non-ASCII characters. [Rust 1.12.0 (2016-09-29): Compatibility Notes](rust-1-12-0-compatibility-notes.md).

## Rust 1.11.0

- Open when checking whether language rules, speed or `rustc` changed in Rust 1.11.0: support nested `cfg_attr` attributes; caching projections speeds up type check dramatically for some workloads; rustc no longer hangs when dependencies recursively re-export submodules. [Rust 1.11.0 (2016-08-18): Language, Performance and Misc](rust-1-11-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.11.0: `BinaryHeap::append`; `Cow` implements `Default`; `BTreeMap::append`. [Rust 1.11.0 (2016-08-18): Stabilized APIs and Libraries](rust-1-11-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.11.0 changed for Cargo, rustdoc and other tools: disallow specifying features of transitive deps; fix empty implementation section on some module pages; rustc is better at finding the MSVC toolchain. [Rust 1.11.0 (2016-08-18): Cargo, Rustdoc and Tooling](rust-1-11-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.11.0 breaks a build, adds warnings or changes behavior: `const`s and `static`s may not have unsized types; `cfg` attribute process has been refactored to fix various bugs. [Rust 1.11.0 (2016-08-18): Compatibility Notes](rust-1-11-0-compatibility-notes.md).

## Rust 1.10.0

- Open when checking whether language rules, error messages, speed or `rustc` changed in Rust 1.10.0: `Copy` types are required to have a trivial implementation of `Clone`; rustc memory usage was reduced by refactoring the context used for type checking; rustdoc: List blanket trait impls. [Rust 1.10.0 (2016-07-07): Language, Performance, Usability and Misc](rust-1-10-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.10.0: `os::windows::fs::OpenOptionsExt::access_mode`; the `abs_sub` method of floats is deprecated; `os::windows::fs::OpenOptionsExt::share_mode`. [Rust 1.10.0 (2016-07-07): Stabilized APIs and Libraries](rust-1-10-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.10.0 changed for Cargo: Cargo.toml supports the `profile.*.panic` option; don't throw away errors with `-p` arguments; report status to stderr instead of stdout. [Rust 1.10.0 (2016-07-07): Cargo](rust-1-10-0-cargo.md).
- Open when an upgrade to Rust 1.10.0 breaks a build, adds warnings or changes behavior: `AtomicBool` is now bool-sized, not word-sized; consistently panic on overflow in `Duration::new`; change `String::truncate` to panic less. [Rust 1.10.0 (2016-07-07): Compatibility Notes](rust-1-10-0-compatibility-notes.md).

## Rust 1.9.0

- Open when checking whether language rules or speed changed in Rust 1.9.0: the `#[deprecated]` attribute when applied to an API will generate warnings when used; `ToString` is specialized for `str`, giving it the same performance as `to_owned`. [Rust 1.9.0 (2016-05-26): Language and Performance](rust-1-9-0-language-and-compiler.md).
- Open when a function, type or implementation may need Rust 1.9.0: `std::panic`; `std::panic::catch_unwind` (renamed from `recover`); `std::panic::resume_unwind` (renamed from `propagate`). [Rust 1.9.0 (2016-05-26): Stabilized APIs](rust-1-9-0-stabilized-apis.md).
- Open when library behavior or trait implementations differ since Rust 1.9.0: `std::sync::Once` is poisoned if its initialization function fails; `cell::Ref` and `cell::RefMut` can contain unsized types; most types implement `fmt::Debug`. [Rust 1.9.0 (2016-05-26): Libraries](rust-1-9-0-libraries.md).
- Open when checking what Rust 1.9.0 changed for Cargo and other tools: Cargo can now run concurrently; passing the `--quiet` flag to a test runner will produce much-abbreviated output; Cargo exports a `CARGO_PKG_AUTHORS` environment variable. [Rust 1.9.0 (2016-05-26): Cargo and Misc](rust-1-9-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.9.0 breaks a build, adds warnings or changes behavior: `std::sync::Once` is poisoned if its initialization function fails; `fn` item types are zero sized, and each `fn` names a unique type. [Rust 1.9.0 (2016-05-26): Compatibility Notes](rust-1-9-0-compatibility-notes.md).

## Rust 1.8.0

- Open when checking whether language rules or speed changed in Rust 1.8.0: inlining hash functions lead to a 3% compile-time improvement in some workloads; avoid quadratic growth in function size due to cleanups. [Rust 1.8.0 (2016-04-14): Language and Performance](rust-1-8-0-language-and-compiler.md).
- Open when library behavior or trait implementations differ since Rust 1.8.0: `str::encode_utf16` (renamed from `utf16_units`); `str::EncodeUtf16` (renamed from `Utf16Units`); `Ref::map`. [Rust 1.8.0 (2016-04-14): Libraries](rust-1-8-0-libraries.md).
- Open when checking what Rust 1.8.0 changed for Cargo and other tools: the `--print targets` flag prints a list of supported targets; `cargo init` creates a new Cargo project in the current directory; Cargo has configuration keys for `-v` and `--color`. [Rust 1.8.0 (2016-04-14): Misc and Cargo](rust-1-8-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.8.0 breaks a build, adds warnings or changes behavior: unstable compiler flags have been further restricted; `--cfg` compiler flags are parsed strictly as identifiers; on Unix, stack overflow triggers a runtime abort instead of a SIGSEGV. [Rust 1.8.0 (2016-04-14): Compatibility Notes](rust-1-8-0-compatibility-notes.md).

## Rust 1.7.0

- Open when library behavior or trait implementations differ since Rust 1.7.0: `Path::strip_prefix` (renamed from relative_from); `path::StripPrefixError` (new error type returned from strip_prefix); `Ipv4Addr`. [Rust 1.7.0 (2016-03-03): Libraries](rust-1-7-0-libraries.md).
- Open when checking what Rust 1.7.0 changed for Cargo and other tools: when running tests with `--test`, rustdoc will pass `--cfg` arguments to the compiler; the compiler is built with RPATH information by default; `rustc` passes `--enable-new-dtags` to GNU ld. [Rust 1.7.0 (2016-03-03): Misc and Cargo](rust-1-7-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.7.0 breaks a build, adds warnings or changes behavior: several bugs in the compiler's visibility calculations were fixed; defaulted type parameters were accidentally accepted in positions that were not intended. [Rust 1.7.0 (2016-03-03): Compatibility Notes](rust-1-7-0-compatibility-notes.md).

## Rust 1.6.0

- Open when checking whether language rules or `rustc` changed in Rust 1.6.0: the `unreachable_code` lint warns when a function call's argument diverges; the parser indicates failures that may be caused by confusingly-similar Unicode characters. [Rust 1.6.0 (2016-01-21): Language and Misc](rust-1-6-0-language-and-compiler.md).
- Open when library behavior or trait implementations differ since Rust 1.6.0: the core library is stable, as are most of its APIs; the `assert_eq!` macro supports arguments that don't implement `Sized`, such as arrays. [Rust 1.6.0 (2016-01-21): Libraries](rust-1-6-0-libraries.md).
- Open when checking what Rust 1.6.0 changed for Cargo: Cargo will look in `$CARGO_HOME/bin` for subcommands by default; Cargo build scripts can specify their dependencies by emitting the `rerun-if-changed` key. [Rust 1.6.0 (2016-01-21): Cargo](rust-1-6-0-cargo.md).
- Open when an upgrade to Rust 1.6.0 breaks a build, adds warnings or changes behavior: the compiler no longer makes use of the `RUST_PATH` environment variable when locating crates; modules and unit/tuple structs may not share the same name. [Rust 1.6.0 (2016-01-21): Compatibility Notes](rust-1-6-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
