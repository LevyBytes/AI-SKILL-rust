# Rust releases of 2026

- Open when Rust 1.100.0 no longer sees that a type implements `Iterator`, which 1.100.1 repairs. [Rust 1.100.1 (2026-11-27)](rust-1-100-1-release.md).
- Open when `wcslen` is missing on UEFI or embedded targets, or FFI `bool` returns are miscompiled on x86_64, fixed in Rust 1.99.1. [Rust 1.99.1 (2026-10-15)](rust-1-99-1-release.md).
- Open when a vtable miscompilation in Rust 1.98.0 is suspected, or when checking its fix. [Rust 1.98.1 (2026-09-03)](rust-1-98-1-release.md).
- Open when checking what Rust 1.98.0 changed: allow shortening lifetime of `&mut` when unsize-coercing, even in an invariant position; `str::substr_range`; change `Location<'_>` lifetime to `'static` in `Panic[Hook]Info`. [Rust 1.98.0 (2026-08-20)](rust-1-98-0-release.md).
- Open when an LLVM optimization in Rust 1.97.0 miscompiles code, or when checking the backported fix. [Rust 1.97.1 (2026-07-16)](rust-1-97-1-release.md).
- Open when checking what Rust 1.97.0 changed: add allow-by-default `dead_code_pub_in_binary` lint for unused pub items in binary crates; `Default for RepeatN`; stabilize `build.warnings` config. [Rust 1.97.0 (2026-07-09)](rust-1-97-0-release.md).
- Open when Cargo times out or retries badly in Rust 1.96.0, or when checking its fixes for CVE-2025-15661, CVE-2026-55199 and CVE-2026-55200. [Rust 1.96.1 (2026-06-30)](rust-1-96-1-release.md).
- Open when checking what Rust 1.96.0 changed: allow passing `expr` metavariable to `cfg`; `assert_matches!`; allow a dependency to specify both a git repository and an alternate registry. [Rust 1.96.0 (2026-05-28)](rust-1-96-0-release.md).
- Open when `std::thread::spawn` fails on `wasm32-wasip1-threads` or Clippy crashes in `match_same_arms` with Rust 1.94.0. [Rust 1.94.1 (2026-03-26)](rust-1-94-1-release.md).
- Open when checking what Rust 1.94.0 changed: impls and impl items inherit `dead_code` lint level of the corresponding traits and trait items; `<[T]>::array_windows`; stabilize the config include key. [Rust 1.94.0 (2026-03-05)](rust-1-94-0-release.md).
- Open when Rust 1.93.0 crashes on a keyword used as an identifier or `clippy::panicking_unwrap` misfires on field access. [Rust 1.93.1 (2026-02-12)](rust-1-93-1-release.md).
- Open when checking what Rust 1.93.0 changed: stabilize declaration of C-style variadic functions for the `system` ABI; `<[MaybeUninit<T>]>::assume_init_drop`; enable CARGO_CFG_DEBUG_ASSERTIONS in build scripts based on profile. [Rust 1.93.0 (2026-01-22)](rust-1-93-0-release.md).

## Rust 1.100.0

- Open when checking whether language rules, `rustc` or targets changed in Rust 1.100.0: stabilize never type; stabilize `-Cprofile-sample-use`; `i686-pc-windows-gnu` is now a tier 2 without host tools target. [Rust 1.100.0 (2026-11-12): Language, Compiler and Platform Support](rust-1-100-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.100.0: stabilize custom allocators; `impl PartialEq<Cow<'_, [U]>> for Vec<T, A>`; map `ENOTSUP` to `ErrorKind::Unsupported`. [Rust 1.100.0 (2026-11-12): Libraries and Stabilized APIs](rust-1-100-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.100.0 changed for Cargo, rustdoc and the test runner: introduced minimum publish age configurations, also known as dependency cooldowns; add new `invalid_markdown_table` rustdoc lint. [Rust 1.100.0 (2026-11-12): Cargo, Rustdoc and Other](rust-1-100-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.100.0 breaks a build, adds warnings or changes behavior: closures now more precisely capture variables used in `if let`; check dyn-compatibility of trait objects in more places; `Infallible` is now a type alias to `!`. [Rust 1.100.0 (2026-11-12): Compatibility Notes](rust-1-100-0-compatibility-notes.md).

## Rust 1.99.0

- Open when checking whether language rules, `rustc` or targets changed in Rust 1.99.0: stabilize C-variadic function definitions; convert `-Ctarget-cpu` into a target-modifier for AVR, AMDGCN and NVPTX; promote `riscv64-unknown-linux-musl` to Tier 2 with host tools. [Rust 1.99.0 (2026-10-01): Language, Compiler, Platform Support and Internal Changes](rust-1-99-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.99.0: iteration on `RangeInclusive` (`a..=b` ranges) is now optimized better in some circumstances; `IntoIterator` for `Box<[T; N]>`; relax `transmute_copy` to accept `?Sized` types. [Rust 1.99.0 (2026-10-01): Libraries and Stabilized APIs](rust-1-99-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.99.0 changed for Cargo and rustdoc: add a new built-in profile `debug`; add new `unused_footnote_definition` rustdoc lint. [Rust 1.99.0 (2026-10-01): Cargo and Rustdoc](rust-1-99-0-cargo-and-tools.md).
- Open when an upgrade to Rust 1.99.0 breaks a build, adds warnings or changes behavior: fully deprecate the legacy integral modules; upgrade `no_mangle_generic_items` into hard error; the `Pin::new_unchecked` has had its safety invariants changed slightly. [Rust 1.99.0 (2026-10-01): Compatibility Notes](rust-1-99-0-compatibility-notes.md).

## Rust 1.95.0

- Open when checking whether language rules, `rustc` or targets changed in Rust 1.95.0: stabilize `if let` guards on match arms; apply patches for CVE-2026-6042 and CVE-2026-40200 to vendored musl; promote `powerpc64-unknown-linux-musl` to Tier 2 with host tools. [Rust 1.95.0 (2026-04-16): Language, Compiler, Platform Support and Internal Changes](rust-1-95-0-language-and-compiler.md).
- Open when a standard library function is new, behaves differently or needs Rust 1.95.0: `thread::scope`: document how join interacts with TLS destructors; `MaybeUninit<[T; N]>: From<[MaybeUninit<T>; N]>`; `MaybeUninit<[T; N]>: AsRef<[MaybeUninit<T>; N]>`. [Rust 1.95.0 (2026-04-16): Libraries and Stabilized APIs](rust-1-95-0-libraries-and-stabilized-apis.md).
- Open when checking what Rust 1.95.0 changed for rustdoc: in search results, rank unstable items lower; add new "hide deprecated items" setting in rustdoc. [Rust 1.95.0 (2026-04-16): Rustdoc](rust-1-95-0-rustdoc.md).
- Open when an upgrade to Rust 1.95.0 breaks a build, adds warnings or changes behavior: array coercions may now result in less inference constraints than before; const-eval: be more consistent in the behavior of padding during typed copies. [Rust 1.95.0 (2026-04-16): Compatibility Notes](rust-1-95-0-compatibility-notes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
