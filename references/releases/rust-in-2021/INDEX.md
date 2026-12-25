# Rust releases of 2021

- Open when checking what Rust 1.57.0 changed: macro attributes may follow `#[derive]` and will see the original (pre-`cfg`) input; `[T; N]::as_mut_slice`; stabilize custom profiles. [Rust 1.57.0 (2021-12-02)](rust-1-57-0-release.md).
- Open when source code may hide bidirectional Unicode characters, and the lints that detect them are needed. [Rust 1.56.1 (2021-11-01)](rust-1-56-1-release.md).
- Open when checking what Rust 1.55.0 changed: `Bound::cloned`; added `cargo d` as an alias for `cargo doc`; updated std's float parsing to use the Eisel-Lemire algorithm. [Rust 1.55.0 (2021-09-09)](rust-1-55-0-release.md).
- Open when checking what Rust 1.54.0 changed: you can now use macros for values in some built-in attributes; `BTreeMap::into_keys`; added the `--prune <spec>` option to `cargo-tree` to remove a package from the dependency graph. [Rust 1.54.0 (2021-07-29)](rust-1-54-0-release.md).
- Open when Rust 1.52.0 reports incremental verification errors, or 1.52.1 builds without incremental compilation. [Rust 1.52.1 (2021-05-10)](rust-1-52-1-release.md).
- Open when checking what Rust 1.50.0 changed: you can now use `const` values for `x` in `[x; N]` array expressions; `bool::then`; added the `[build.rustc-workspace-wrapper]` option. [Rust 1.50.0 (2021-02-11)](rust-1-50-0-release.md).

## Rust 1.56.0

- Open when checking whether language rules or `rustc` changed in Rust 1.56.0: the 2021 Edition is now stable; upgrade to LLVM 13; LLVM is compiled with PGO in published x86_64-unknown-linux-gnu artifacts. [Rust 1.56.0 (2021-10-21): Language, Compiler and Internal changes](rust-1-56-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.56.0: allow writing of incomplete UTF-8 sequences via stdout/stderr on Windows; `std::os::unix::fs::chroot`; prefer `AtomicU{64,128}` over Mutex for Instant backsliding protection. [Rust 1.56.0 (2021-10-21): Libraries and Stabilised APIs](rust-1-56-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.56.0 changed for Cargo: Cargo supports specifying a minimum supported Rust version in Cargo.toml. [Rust 1.56.0 (2021-10-21): Cargo](rust-1-56-0-cargo.md).
- Open when an upgrade to Rust 1.56.0 breaks a build, adds warnings or changes behavior: update to new argument parsing rules on Windows; disallow the aapcs calling convention on aarch64; make `SEMICOLON_IN_EXPRESSIONS_FROM_MACROS` warn by default. [Rust 1.56.0 (2021-10-21): Compatibility notes](rust-1-56-0-compatibility-notes.md).

## Rust 1.53.0

- Open when checking whether language rules or `rustc` changed in Rust 1.53.0: you can now use unicode for identifiers; updated the minimum external LLVM version to LLVM 10; rework the `std::sys::windows::alloc` implementation. [Rust 1.53.0 (2021-06-17): Language, Compiler and Internal Only](rust-1-53-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.53.0: `slice::IterMut<'_, T>` now implements `AsRef<[T]>`; `AtomicBool::fetch_update`; arrays of any length now implement `IntoIterator`. [Rust 1.53.0 (2021-06-17): Libraries and Stabilised APIs](rust-1-53-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.53.0 changed for Cargo and rustdoc: Cargo now supports git repositories where the default `HEAD` branch is not "master"; added the `rustdoc::bare_urls` lint that warns when you have URLs without hyperlinks. [Rust 1.53.0 (2021-06-17): Cargo and Rustdoc](rust-1-53-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.53.0 breaks a build, adds warnings or changes behavior: implement token-based handling of attributes during expansion; the added `BITS` constant may conflict with external definitions. [Rust 1.53.0 (2021-06-17): Compatibility Notes](rust-1-53-0-compatibility-notes.md).

## Rust 1.52.0

- Open when checking whether language rules or `rustc` changed in Rust 1.52.0: you can now cast mutable references to arrays to a pointer of the same type as the element; upgraded the default LLVM to LLVM 12; `s390x-unknown-linux-musl`. [Rust 1.52.0 (2021-05-06): Language, Compiler and Internal Only](rust-1-52-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.52.0: `OsString` now implements `Extend` and `FromIterator`; `Arguments::as_str`; `cmp::Reverse` now has `#[repr(transparent)]` representation. [Rust 1.52.0 (2021-05-06): Libraries and Stabilised APIs](rust-1-52-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.52.0 changed for rustdoc and other tools: rustdoc now supports argument files; you can now pass multiple filters to tests; rustdoc now generates smart punctuation for documentation. [Rust 1.52.0 (2021-05-06): Rustdoc and Misc](rust-1-52-0-rustdoc-and-tools.md).
- Open when an upgrade to Rust 1.52.0 breaks a build, adds warnings or changes behavior: Cargo build scripts are now forbidden from setting `RUSTC_BOOTSTRAP`; removed support for the `x86_64-rumprun-netbsd` target. [Rust 1.52.0 (2021-05-06): Compatibility Notes](rust-1-52-0-compatibility-notes.md).

## Rust 1.51.0

- Open when checking whether language rules or `rustc` changed in Rust 1.51.0: added the `-Csplit-debuginfo` codegen option for macOS platforms; consistently avoid constructing optimized MIR when not doing codegen. [Rust 1.51.0 (2021-03-25): Language, Compiler and Internal Only](rust-1-51-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.51.0: `Box::downcast` is now also implemented for any `dyn Any + Send + Sync` object; `Arc::decrement_strong_count`; `str` now implements `AsMut<str>`. [Rust 1.51.0 (2021-03-25): Libraries and Stabilized APIs](rust-1-51-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.51.0 changed for Cargo, rustdoc and other tools: added the `split-debuginfo` profile option to control the -Csplit-debuginfo codegen option; rustdoc will now include documentation for methods available from _nested_ `Deref` traits. [Rust 1.51.0 (2021-03-25): Cargo, Rustdoc and Misc](rust-1-51-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.51.0 breaks a build, adds warnings or changes behavior: WASI platforms no longer use the `wasm-bindgen` ABI, and instead use the wasm32 ABI; `rustc` no longer promotes division, modulo and indexing operations to `const` that could fail. [Rust 1.51.0 (2021-03-25): Compatibility Notes](rust-1-51-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
