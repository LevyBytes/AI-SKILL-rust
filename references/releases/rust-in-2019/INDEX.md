# Rust releases of 2019

- Open when checking what Rust 1.40.0 changed: the `meta` pattern matcher in `macro_rules!` now correctly matches the modern attribute syntax; `BTreeMap::get_key_value`; Cargo will now always display warnings, rather than only on fresh builds. [Rust 1.40.0 (2019-12-19)](rust-1-40-0-release.md).
- Open when checking what Rust 1.39.0 changed: you can now use certain attributes on function, closure, and function pointer parameters; `Pin::into_inner`; you can now publish git dependencies if supplied with a `version`. [Rust 1.39.0 (2019-11-07)](rust-1-39-0-release.md).
- Open when checking what Rust 1.38.0 changed: the `#[global_allocator]` attribute can now be used in submodules; `<*const T>::cast`; added pipelined compilation support to `cargo`. [Rust 1.38.0 (2019-09-26)](rust-1-38-0-release.md).
- Open when checking what Rust 1.37.0 changed: `#[must_use]` will now warn if the type is contained in a tuple, `Box`, or an array and unused; `BufReader::buffer`; `mem::MaybeUninit<T>` is now ABI-compatible with `T`. [Rust 1.37.0 (2019-08-15)](rust-1-37-0-release.md).
- Open when checking what Rust 1.36.0 changed: Non-Lexical Lifetimes are now enabled on the 2015 edition; `VecDeque::rotate_left`; you can now pass the `--offline` flag to run cargo without accessing the network. [Rust 1.36.0 (2019-07-04)](rust-1-36-0-release.md).
- Open when checking what Rust 1.35.0 changed: `f32::copysign`; `Thread` will now show its ID in `Debug` output; added the `armv6-unknown-freebsd-gnueabihf` and `armv7-unknown-freebsd-gnueabihf` targets. [Rust 1.35.0 (2019-05-23)](rust-1-35-0-release.md).
- Open when checking why `Error::type_id` was destabilized (a security fix), or two Clippy lints that misfired in Rust 1.34.0. [Rust 1.34.1 (2019-04-25) and 1.34.2 (2019-05-14)](rust-1-34-1-and-1-34-2-releases.md).
- Open when checking what Rust 1.34.0 changed: you can now use `#[deprecated = "reason"]` as a shorthand for `#[deprecated(note = "reason")]`; you can now use alternative registries to crates.io; you can now target `powerpc64-unknown-freebsd`. [Rust 1.34.0 (2019-04-11)](rust-1-34-0-release.md).

## Rust 1.33.0

- Open when checking whether language rules or `rustc` changed in Rust 1.33.0: you can now use the `cfg(target_vendor)` attribute; you can now set a linker flavor for `rustc` with the `-Clinker-flavor` command line argument. [Rust 1.33.0 (2019-02-28): Language and Compiler](rust-1-33-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.33.0: the `get` method for all `NonZero` types is now `const`; `unix::FileExt::read_exact_at`; `Ipv4Addr::new` is now a `const` function. [Rust 1.33.0 (2019-02-28): Libraries and Stabilized APIs](rust-1-33-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.33.0 changed for Cargo: Cargo should now rebuild a crate if a file was modified during the initial build. [Rust 1.33.0 (2019-02-28): Cargo](rust-1-33-0-cargo.md).
- Open when an upgrade to Rust 1.33.0 breaks a build, adds warnings or changes behavior: libtest no longer creates a new thread for each test when `--test-threads=1`. [Rust 1.33.0 (2019-02-28): Compatibility Notes](rust-1-33-0-compatibility-notes.md).

## Rust 1.32.0

- Open when checking whether language rules or `rustc` changed in Rust 1.32.0: the default allocator has changed from jemalloc to the default allocator on your system; added the `aarch64-pc-windows-msvc` target. [Rust 1.32.0 (2019-01-17): Language and Compiler](rust-1-32-0-language-and-compiler.md).
- Open when library behavior or trait implementations differ since Rust 1.32.0: `PathBuf` now implements `FromStr`; `Box<[T]>` now implements `FromIterator<T>`; the `dbg!` macro has been stabilized. [Rust 1.32.0 (2019-01-17): Libraries](rust-1-32-0-libraries.md).
- Open when a function, type or implementation may need Rust 1.32.0: `i8::to_be_bytes`; `i8::to_le_bytes`; `i8::to_ne_bytes`. [Rust 1.32.0 (2019-01-17): Stabilized APIs](rust-1-32-0-stabilized-apis.md).
- Open when checking what Rust 1.32.0 changed for Cargo and other tools: you can now run `cargo c` as an alias for `cargo check`; `libproc_macro` has been added to the `rust-src` distribution; usernames are now allowed in alt registry URLs. [Rust 1.32.0 (2019-01-17): Cargo and Misc](rust-1-32-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.32.0 breaks a build, adds warnings or changes behavior. [Rust 1.32.0 (2019-01-17): Compatibility Notes](rust-1-32-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
