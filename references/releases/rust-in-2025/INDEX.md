# Rust releases of 2025

- Open when checking what Rust 1.92.0 changed: document `MaybeUninit` representation and validity; `NonZero<u{N}>::div_ceil`; added a new chapter to the Cargo book, "Optimizing Build Performance". [Rust 1.92.0 (2025-12-11)](rust-1-92-0-release.md).
- Open when Cargo does not lock the build on illumos or `wasm_import_module` is lost across crates with Rust 1.91.0. [Rust 1.91.1 (2025-11-10)](rust-1-91-1-release.md).
- Open when checking what Rust 1.90.0 changed: split up the `unknown_or_malformed_diagnostic_attributes` lint; `u{n}::checked_sub_signed`; use `gix` for `cargo package`. [Rust 1.90.0 (2025-09-18)](rust-1-90-0-release.md).
- Open when checking what Rust 1.88.0 changed: stabilize `#![feature(let_chains)]` in the 2024 edition; `Cell::update`; stabilize automatic garbage collection. [Rust 1.88.0 (2025-06-26)](rust-1-88-0-release.md).
- Open when merged doctests of the 2024 edition or `std::fs::rename` on Windows 10 version 1607 fail with Rust 1.85.0. [Rust 1.85.1 (2025-03-18)](rust-1-85-1-release.md).
- Open when Rust 1.84.0 crashes on duplicate crates or fails to build from source, or when checking what 1.84.1 fixed. [Rust 1.84.1 (2025-01-30)](rust-1-84-1-release.md).
- Open when checking what Rust 1.84.0 changed: allow `#[deny]` inside `#[forbid]` as a no-op; `Ipv6Addr::is_unique_local`; stabilize MSRV-aware resolver config. [Rust 1.84.0 (2025-01-09)](rust-1-84-0-release.md).

## Rust 1.91.0

- Open when checking whether language rules, `rustc` or targets changed in Rust 1.91.0: add `dangling_pointers_from_locals` lint to warn against dangling pointers from local variables; don't warn on never-to-any `as` casts as unreachable; update to LLVM 21. [Rust 1.91.0 (2025-10-30): Language, Compiler, Platform Support and Internal Changes](rust-1-91-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.91.0: print thread ID in panic message; `Path::file_prefix`; fix overly restrictive lifetime in `core::panic::Location::file` return type. [Rust 1.91.0 (2025-10-30): Libraries and Stabilized APIs](rust-1-91-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.91.0 changed for Cargo and rustdoc: in search results, rank doc aliases lower than non-alias items with the same name; raw pointers now work in type-based search like references. [Rust 1.91.0 (2025-10-30): Cargo and Rustdoc](rust-1-91-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.91.0 breaks a build, adds warnings or changes behavior: always require coroutine captures to be drop-live; apple: Always pass SDK root when linking with `cc`, and pass it via `SDKROOT` env var. [Rust 1.91.0 (2025-10-30): Compatibility Notes](rust-1-91-0-compatibility-notes.md).

## Rust 1.89.0

- Open when checking whether language rules, `rustc` or targets changed in Rust 1.89.0: stabilize explicitly inferred const arguments (`feature(generic_arg_infer)`); default to non-leaf frame pointers on aarch64-linux; add a warn-by-default `mismatched_lifetime_syntaxes` lint. [Rust 1.89.0 (2025-08-07): Language, Compiler, Platform Support and Internal Changes](rust-1-89-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.89.0: specify the base path for `file!`; `NonZero<char>`; allow storing `format_args!()` in a variable. [Rust 1.89.0 (2025-08-07): Libraries and Stabilized APIs](rust-1-89-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.89.0 changed for Cargo and rustdoc: stabilize doctest-xcompile; on mobile, make the sidebar full width and linewrap. [Rust 1.89.0 (2025-08-07): Cargo and Rustdoc](rust-1-89-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.89.0 breaks a build, adds warnings or changes behavior: make `missing_fragment_specifier` an unconditional error; sized Hierarchy: Part I; error on recursive opaque types earlier in the type checker. [Rust 1.89.0 (2025-08-07): Compatibility Notes](rust-1-89-0-compatibility-notes.md).

## Rust 1.87.0

- Open when checking whether language rules, `rustc` or targets changed in Rust 1.87.0: stabilize `asm_goto` feature; x86: make SSE2 required for i686 targets and use it to pass SIMD types; remove `i586-pc-windows-msvc` target. [Rust 1.87.0 (2025-05-15): Language, Compiler, Platform Support and Internal Changes](rust-1-87-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.87.0: stabilize the anonymous pipe API; `Vec::extract_if`; add support for unbounded left/right shift operations. [Rust 1.87.0 (2025-05-15): Libraries and Stabilized APIs](rust-1-87-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.87.0 changed for Cargo: add terminal integration via ANSI OSC 9;4 sequences; chore: bump openssl to v3; feat(package): add --exclude-lockfile flag. [Rust 1.87.0 (2025-05-15): Cargo](rust-1-87-0-cargo.md).
- Open when an upgrade to Rust 1.87.0 breaks a build, adds warnings or changes behavior: Rust now raises an error for macro invocations inside the `#![crate_name]` attribute; unstable fields are now always considered to be inhabited. [Rust 1.87.0 (2025-05-15): Compatibility Notes](rust-1-87-0-compatibility-notes.md).

## Rust 1.86.0

- Open when checking whether language rules, `rustc` or targets changed in Rust 1.86.0: stabilize upcasting trait objects to supertraits; debug-assert that raw pointers are non-null on access; replace `i686-unknown-redox` target with `i586-unknown-redox`. [Rust 1.86.0 (2025-04-03): Language, Compiler, Platform Support and Internal Changes](rust-1-86-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.86.0: remove `RustcDecodable` and `RustcEncodable`; `{float}::next_down`; deprecate libtest's `--logfile` option. [Rust 1.86.0 (2025-04-03): Libraries and Stabilized APIs](rust-1-86-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.86.0 changed for Cargo and rustdoc: error if both `--package` and `--workspace` are passed but the requested package is missing; add a sans-serif font setting; simplify the implementation of `SourceID` comparisons. [Rust 1.86.0 (2025-04-03): Cargo and Rustdoc](rust-1-86-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.86.0 breaks a build, adds warnings or changes behavior: the `wasm_c_abi` future compatibility warning is now a hard error; remove long-deprecated no-op attributes `#![no_start]` and `#![crate_id]`. [Rust 1.86.0 (2025-04-03): Compatibility Notes](rust-1-86-0-compatibility-notes.md).

## Rust 1.85.0

- Open when checking whether language rules, `rustc` or targets changed in Rust 1.85.0: the 2024 Edition is now stable; promote `powerpc64le-unknown-linux-musl` to tier 2 with host tools; build `x86_64-unknown-linux-gnu` with LTO for C/C++ code (e.g., `jemalloc`). [Rust 1.85.0 (2025-02-20): Language, Compiler, Platform Support and Internal Changes](rust-1-85-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.85.0: panics in the standard library now have a leading `library/` in their path; `BuildHasherDefault::new`; `ptr::fn_addr_eq`. [Rust 1.85.0 (2025-02-20): Libraries and Stabilized APIs](rust-1-85-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.85.0 changed for Cargo and rustdoc: add future-incompatibility warning against keywords in cfgs and add raw-idents; doc comment on impl blocks shows the first line, even when the impl block is collapsed. [Rust 1.85.0 (2025-02-20): Cargo and Rustdoc](rust-1-85-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.85.0 breaks a build, adds warnings or changes behavior: disable potentially incorrect type inference if there are trivial and non-trivial where-clauses; make `core::ffi::c_char` signedness more closely match that of the platform-default `char`. [Rust 1.85.0 (2025-02-20): Compatibility Notes](rust-1-85-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
