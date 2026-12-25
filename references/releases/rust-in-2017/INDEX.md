# Rust releases of 2017

- Open when Cargo of Rust 1.22.0 fails on macOS 10.13 High Sierra. [Rust 1.22.1 (2017-11-22)](rust-1-22-1-release.md).
- Open when checking what Rust 1.22.0 changed: `non_snake_case` lint now allows extern no-mangle functions; changed `[root]` to `[package]` in `Cargo.lock`; allow atomic operations up to 32 bits on `armv5te_unknown_linux_gnueabi`. [Rust 1.22.0 (2017-11-22)](rust-1-22-0-release.md).
- Open when checking what Rust 1.21.0 changed: you can now use static references for literals; you can now call `cargo install` with multiple package names; generate builtin impls for `Clone` for all arrays and tuples that are `T: Clone`. [Rust 1.21.0 (2017-10-12)](rust-1-21-0-release.md).
- Open when checking what Rust 1.18.0 changed: refactor of trait object type parsing; `Child::try_wait`; added partial Pijul support. [Rust 1.18.0 (2017-06-08)](rust-1-18-0-release.md).
- Open when checking the signature fix of `vec::IntoIter::as_mut_slice` or compiler builtins built with `-fPIC`. [Rust 1.15.1 (2017-02-09)](rust-1-15-1-release.md).

## Rust 1.20.0

- Open when checking whether language rules or `rustc` changed in Rust 1.20.0: associated constants are now stabilised; struct fields are now properly coerced to the expected field type; a lot of macro bugs are now fixed. [Rust 1.20.0 (2017-08-31): Language and Compiler](rust-1-20-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.20.0: relaxed Debug constraints on `{HashMap,BTreeMap}::{Keys,Values}`; `CStr::into_c_string`; impl `PartialEq`, `Eq`, `PartialOrd`, `Ord`, `Debug`, `Hash` for unsized tuples. [Rust 1.20.0 (2017-08-31): Libraries and Stabilized APIs](rust-1-20-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.20.0 changed for Cargo: Cargo API token location moved from `~/.cargo/config` to `~/.cargo/credentials`; you can now specify version of a binary when installed through `cargo install` using `--vers`. [Rust 1.20.0 (2017-08-31): Cargo](rust-1-20-0-cargo.md).
- Open when an upgrade to Rust 1.20.0 breaks a build, adds warnings or changes behavior. [Rust 1.20.0 (2017-08-31): Compatibility Notes](rust-1-20-0-compatibility-notes.md).

## Rust 1.19.0

- Open when checking whether language rules or `rustc` changed in Rust 1.19.0: numeric fields can now be used for creating tuple structs; add support for bootstrapping the Rust compiler toolchain on Android; macro recursion limit increased to 1024 from 64. [Rust 1.19.0 (2017-07-20): Language and Compiler](rust-1-19-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.19.0: `String` now implements `FromIterator<Cow<'a, str>>` and `Extend<Cow<'a, str>>`; `OsString::shrink_to_fit`; `Vec` now implements `From<&mut [T]>`. [Rust 1.19.0 (2017-07-20): Libraries and Stabilized APIs](rust-1-19-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.19.0 changed for Cargo and other tools: subcommands now replace the current process rather than spawning a new child process; added `rust-windbg.cmd` for loading rust `.natvis` files in the Windows Debugger. [Rust 1.19.0 (2017-07-20): Cargo and Misc](rust-1-19-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.19.0 breaks a build, adds warnings or changes behavior: `MutexGuard<T>` may only be `Sync` if `T` is `Sync`; `-Z` flags are now no longer allowed to be used on the stable compiler. [Rust 1.19.0 (2017-07-20): Compatibility Notes](rust-1-19-0-compatibility-notes.md).

## Rust 1.17.0

- Open when checking whether language rules or `rustc` changed in Rust 1.17.0: the lifetime of statics and consts defaults to `'static`; exit quickly on only `--emit dep-info`; fields of structs may be initialized without duplicating the field/variable names. [Rust 1.17.0 (2017-04-27): Language and Compiler](rust-1-17-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.17.0: `Arc::into_raw`; `BTreeMap` and `BTreeSet` can iterate over ranges; `Arc::from_raw`. [Rust 1.17.0 (2017-04-27): Stabilized APIs and Libraries](rust-1-17-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.17.0 changed for Cargo and other tools: add `cargo check --all`; documentation is rendered with mdbook instead of the obsolete, in-tree `rustbook`; add an option to ignore SSL revocation checking. [Rust 1.17.0 (2017-04-27): Cargo and Misc](rust-1-17-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.17.0 breaks a build, adds warnings or changes behavior: Rust 1.17 does not correctly detect the MSVC 2017 linker; when coercing to an unsized type lifetimes must be equal; in-tree crates are verified to be unstable. [Rust 1.17.0 (2017-04-27): Compatibility Notes](rust-1-17-0-compatibility-notes.md).

## Rust 1.16.0

- Open when checking whether language rules or `rustc` changed in Rust 1.16.0: the compiler's `dead_code` lint now accounts for type aliases; fix `transmute::<T, U>` where `T` requires a bigger alignment than `U`; the stock standard library can be compiled for Redox OS. [Rust 1.16.0 (2017-03-16): Language, Compiler and Misc](rust-1-16-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.16.0: `VecDeque::truncate`; `IpAddr` implements `From<Ipv4Addr>` and `From<Ipv6Addr>`; `VecDeque::resize`. [Rust 1.16.0 (2017-03-16): Stabilized APIs and Libraries](rust-1-16-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.16.0 changed for Cargo: the `cargo check` command does a type check of a project without building it; crates.io will display CI badges from Travis and AppVeyor, if specified in Cargo.toml. [Rust 1.16.0 (2017-03-16): Cargo](rust-1-16-0-cargo.md).
- Open when an upgrade to Rust 1.16.0 breaks a build, adds warnings or changes behavior: uninhabitable enums (those without any variants) no longer permit wildcard match patterns; in this release, references to uninhabited types can not be pattern-matched. [Rust 1.16.0 (2017-03-16): Compatibility Notes](rust-1-16-0-compatibility-notes.md).

## Rust 1.15.0

- Open when checking whether language rules, `rustc` or speed changed in Rust 1.15.0: basic procedural macros allowing custom `#[derive]`, aka "macros 1.1", are stable; on Windows, the compiler will apply dllimport attributes when linking to extern functions. [Rust 1.15.0 (2017-02-02): Language, Compiler, Compiler Performance and Misc](rust-1-15-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.15.0: `std::iter::Iterator::min_by`; the standard sorting algorithm has been rewritten for dramatic performance improvements; `std::iter::Iterator::max_by`. [Rust 1.15.0 (2017-02-02): Stabilized APIs and Libraries](rust-1-15-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.15.0 changed for Cargo and other tools: add `--all` flag to `cargo test`; rustdoc supports a `--playground-url` flag; compile statically against the MSVC CRT. [Rust 1.15.0 (2017-02-02): Cargo and Tooling](rust-1-15-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.15.0 breaks a build, adds warnings or changes behavior: a number of minor changes to name resolution have been activated; higher-ranked lifetimes are no longer allowed to appear _only_ in associated types. [Rust 1.15.0 (2017-02-02): Compatibility Notes](rust-1-15-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
