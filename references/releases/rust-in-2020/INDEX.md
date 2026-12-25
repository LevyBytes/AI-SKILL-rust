# Rust releases of 2020

- Open when checking what Rust 1.49.0 changed: unions can now implement `Drop`, and you can now have a field in a union with `ManuallyDrop<T>`; `slice::select_nth_unstable`; demoted `i686-unknown-freebsd` from host tier 2 to target tier 2 support. [Rust 1.49.0 (2020-12-31)](rust-1-49-0-release.md).
- Open when checking what Rust 1.48.0 changed: the `unsafe` keyword is now syntactically permitted on modules; `slice::as_ptr_range`; `io::Write` is now implemented for `&ChildStdin` `&Sink`, `&Stdout`, and `&Stderr`. [Rust 1.48.0 (2020-11-19)](rust-1-48-0-release.md).
- Open when checking what Rust 1.47.0 changed: closures will now warn when not used; `Ident::new_raw`; `build-dependencies` are now built with opt-level 0 by default. [Rust 1.47.0 (2020-10-08)](rust-1-47-0-release.md).
- Open when checking what Rust 1.46.0 changed: `if`, `match`, and `loop` expressions can now be used in const functions; `Option::zip`; `CARGO_BIN_NAME` and `CARGO_CRATE_NAME`. [Rust 1.46.0 (2020-08-27)](rust-1-46-0-release.md).
- Open when Rust 1.45.0 miscompiles constants behind references, or tuple struct patterns and `track_caller` trait objects break. [Rust 1.45.1 (2020-07-30) and 1.45.2 (2020-08-03)](rust-1-45-1-and-1-45-2-releases.md).
- Open when `rustfmt_skip` in `cfg_attr` is rejected or finding a backtrace crashes on macOS with Rust 1.44.0. [Rust 1.44.1 (2020-06-18)](rust-1-44-1-release.md).
- Open when checking the OpenSSL update for CVE-2020-1967 or the AVX-512 features repaired in Rust 1.43.1. [Rust 1.43.1 (2020-05-07)](rust-1-43-1-release.md).
- Open when checking what Rust 1.42.0 changed: you can now use `#[repr(transparent)]` on univariant `enum`s; `CondVar::wait_while`; `iter::Empty<T>` now implements `Send` and `Sync` for any `T`. [Rust 1.42.0 (2020-03-12)](rust-1-42-0-release.md).
- Open when `Layout::repeat` callers are miscompiled or types of static items go unchecked with Rust 1.41.0. [Rust 1.41.1 (2020-02-27)](rust-1-41-1-release.md).
- Open when checking what Rust 1.41.0 changed: you can now pass type parameters to foreign items when implementing traits; `Result::map_or`; Cargo will now document all the private items for binary crates by default. [Rust 1.41.0 (2020-01-30)](rust-1-41-0-release.md).

## Rust 1.45.0

- Open when checking whether language rules or `rustc` changed in Rust 1.45.0: out of range float to int conversions using `as` has been defined as a saturating conversion; you can now override individual target features through the `target-feature` flag. [Rust 1.45.0 (2020-07-16): Language, Compiler and Internals Only](rust-1-45-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.45.0: `net::{SocketAddr, SocketAddrV4, SocketAddrV6}` now implements `PartialOrd` and `Ord`; `Arc::as_ptr`; `proc_macro::TokenStream` now implements `Default`. [Rust 1.45.0 (2020-07-16): Libraries and Stabilized APIs](rust-1-45-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.45.0 changed for Cargo and other tools: Cargo uses the `embed-bitcode` flag to optimize disk usage and build time; rustdoc now supports strikethrough text in Markdown; added an emoji to Rustdoc's deprecated API message. [Rust 1.45.0 (2020-07-16): Cargo and Misc](rust-1-45-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.45.0 breaks a build, adds warnings or changes behavior: `{f32, f64}::powi` now returns a slightly different value on Windows; rustdoc's CLI's extra error exit codes have been removed. [Rust 1.45.0 (2020-07-16): Compatibility Notes](rust-1-45-0-compatibility-notes.md).

## Rust 1.44.0

- Open when checking whether language rules or `rustc` changed in Rust 1.44.0: you can now use `async/.await` with `#[no_std]` enabled; rustc now respects the `-C codegen-units` flag in incremental mode; added the `unused_braces` lint. [Rust 1.44.0 (2020-06-04): Language, Compiler and Internal Only](rust-1-44-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.44.0: special cased `vec![]` to map directly to `Vec::new()`; `PathBuf::with_capacity`; `convert::Infallible` now implements `Hash`. [Rust 1.44.0 (2020-06-04): Libraries and Stabilized APIs](rust-1-44-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.44.0 changed for Cargo and other tools: added the `cargo tree` command which will print a tree graph of your dependencies. [Rust 1.44.0 (2020-06-04): Cargo and Misc](rust-1-44-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.44.0 breaks a build, adds warnings or changes behavior: removed the `-C no_integrated_as` flag from rustc; the minimum required external LLVM version has been bumped to LLVM 8. [Rust 1.44.0 (2020-06-04): Compatibility Notes](rust-1-44-0-compatibility-notes.md).

## Rust 1.43.0

- Open when checking whether language rules or `rustc` changed in Rust 1.43.0: attributes such as `#[cfg()]` can now be used on `if` expressions; you can now pass multiple lint flags to rustc to override the previous flags; improved how rustc generates drop code. [Rust 1.43.0 (2020-04-23): Language, Compiler, Misc and Internal Only](rust-1-43-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.43.0: `u8::is_ascii` is now `const`; `Once::is_completed`; `String` now implements `AsMut<str>`. [Rust 1.43.0 (2020-04-23): Libraries and Stabilized APIs](rust-1-43-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.43.0 changed for Cargo: you can now set config `[profile]`s in your `.cargo/config`, or through your environment. [Rust 1.43.0 (2020-04-23): Cargo](rust-1-43-0-cargo.md).
- Open when an upgrade to Rust 1.43.0 breaks a build, adds warnings or changes behavior: having trailing syntax in the `assert!` macro is now a hard error; fixed `Self` not having the correctly inferred type. [Rust 1.43.0 (2020-04-23): Compatibility Notes](rust-1-43-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
