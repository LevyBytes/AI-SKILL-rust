# Rust releases of 2024

- Open when checking what Rust 1.81.0 changed: abort on uncaught panics in `extern "C"` functions; `core::error`; generated `.cargo_vcs_info.json` is always included, even when `--allow-dirty` is passed. [Rust 1.81.0 (2024-09-05)](rust-1-81-0-release.md).
- Open when float comparisons are miscompiled by jump threading, or the `dead_code` lint changed its findings, with Rust 1.80.0. [Rust 1.80.1 (2024-08-08)](rust-1-80-1-release.md).
- Open when checking what Rust 1.78.0 changed: stabilize `#[cfg(target_abi = ...)]`; `impl Read for &Stdin`; stabilize lockfile v4. [Rust 1.78.0 (2024-05-02)](rust-1-78-0-release.md).
- Open when checking the fix for CVE-2024-24576, arguments of Windows batch files, or the debug info that Rust 1.77.0 stripped on Windows. [Rust 1.77.1 (2024-03-28) and 1.77.2 (2024-04-09)](rust-1-77-1-and-1-77-2-releases.md).
- Open when checking what Rust 1.77.0 changed: reveal opaque types within the defining body for exhaustiveness checking; `array::each_ref`; extend the build directive syntax with `cargo::`. [Rust 1.77.0 (2024-03-21)](rust-1-77-0-release.md).
- Open when checking what Rust 1.76.0 changed: document Rust ABI compatibility between various types; `Arc::unwrap_or_clone`; add a column number to `dbg!()`. [Rust 1.76.0 (2024-02-08)](rust-1-76-0-release.md).

## Rust 1.83.0

- Open when checking whether language rules or `rustc` changed in Rust 1.83.0: stabilize `&mut`, `*mut`, `&Cell`, and `*const Cell` in const; deprecate unsound `-Csoft-float` flag; allow creating references to statics in `const` initializers. [Rust 1.83.0 (2024-11-28): Language and Compiler](rust-1-83-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.83.0: implement `PartialEq` for `ExitCode`; `BufRead::skip_until`; implement `Default` for `HashMap`/`HashSet` iterators that don't already have it. [Rust 1.83.0 (2024-11-28): Libraries and Stabilized APIs](rust-1-83-0-libraries-and-stabilized-apis.md).
- Open when a `const fn` calls an older function and needs to know whether Rust 1.83.0 allowed it: `Cell::into_inner`; `Duration::as_secs_f32`. [Rust 1.83.0 (2024-11-28): Stabilized APIs in const contexts](rust-1-83-0-stabilized-in-const-contexts.md).
- Open when checking what Rust 1.83.0 changed for Cargo and rustdoc: added `package.autolib` to the manifest, allowing `[lib]` auto-discovery to be disabled; declare support level for each crate in Cargo's Charter / crate docs. [Rust 1.83.0 (2024-11-28): Cargo and Rustdoc](rust-1-83-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.83.0 breaks a build, adds warnings or changes behavior: warn against function pointers using unsupported ABI strings; check well-formedness of the source type's signature in fn pointer casts. [Rust 1.83.0 (2024-11-28): Compatibility Notes](rust-1-83-0-compatibility-notes.md).

## Rust 1.82.0

- Open when checking whether language rules or `rustc` changed in Rust 1.82.0: don't make statement nonterminals match pattern nonterminals; promote riscv64gc-unknown-linux-musl to tier 2; update to LLVM 19. [Rust 1.82.0 (2024-10-17): Language, Compiler and Internal Changes](rust-1-82-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.82.0: generalize `{Rc,Arc}::make_mut()` to `Path`, `OsStr`, and `CStr`; `std::thread::Builder::spawn_unchecked`; `std::str::CharIndices::offset`. [Rust 1.82.0 (2024-10-17): Libraries and Stabilized APIs](rust-1-82-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.82.0 changed for Cargo: feat: Add `info` cargo subcommand. [Rust 1.82.0 (2024-10-17): Cargo](rust-1-82-0-cargo.md).
- Open when an upgrade to Rust 1.82.0 breaks a build, adds warnings or changes behavior: illumos/Solaris now sets `MSG_NOSIGNAL` when writing to sockets; Rust now raises unsafety errors for union patterns in parameter-position. [Rust 1.82.0 (2024-10-17): Compatibility Notes](rust-1-82-0-compatibility-notes.md).

## Rust 1.80.0

- Open when checking whether language rules or `rustc` changed in Rust 1.80.0: document maximum allocation size; update cc crate to v1.0.97 allowing additional spectre mitigations on MSVC targets; allow zero-byte offsets and ZST read/writes on arbitrary pointers. [Rust 1.80.0 (2024-07-25): Language, Compiler and Internal Changes](rust-1-80-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.80.0: add `size_of` and `size_of_val` and `align_of` and `align_of_val` to the prelude; `impl Default for Rc<CStr>`; abort a process when FD ownership is violated. [Rust 1.80.0 (2024-07-25): Libraries and Stabilized APIs](rust-1-80-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.80.0 changed for Cargo and rustdoc: stabilize `-Zcheck-cfg` as always enabled; allow searching for references; warn, rather than fail publish, if a target is excluded. [Rust 1.80.0 (2024-07-25): Cargo and Rustdoc](rust-1-80-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.80.0 breaks a build, adds warnings or changes behavior: rustfmt estimates line lengths differently when using non-ascii characters; type aliases are now handled correctly in orphan check; allow instructing rustdoc to read from stdin via `-`. [Rust 1.80.0 (2024-07-25): Compatibility Notes](rust-1-80-0-compatibility-notes.md).

## Rust 1.79.0

- Open when checking whether language rules or `rustc` changed in Rust 1.79.0: stabilize inline `const {}` expressions; define `-C strip` to only affect binaries, not artifacts like `.pdb`; stabilize `-Crelro-level` for controlling runtime link hardening. [Rust 1.79.0 (2024-06-13): Language and Compiler](rust-1-79-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.79.0: implement `FromIterator` for `(impl Default + Extend, impl Default + Extend)`; `{integer}::unchecked_add`; implement `{Div,Rem}Assign<NonZero<X>>` on `X`. [Rust 1.79.0 (2024-06-13): Libraries and Stabilized APIs](rust-1-79-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.79.0 changed for Cargo and rustdoc: prevent dashes in `lib.name`, always normalizing to `_`; always display stability version even if it's the same as the containing item; support typing `/` in docs to begin a search. [Rust 1.79.0 (2024-06-13): Cargo and Rustdoc](rust-1-79-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.79.0 breaks a build, adds warnings or changes behavior: update the minimum external LLVM to 17; check return types of function types for well-formedness. [Rust 1.79.0 (2024-06-13): Compatibility Notes](rust-1-79-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
