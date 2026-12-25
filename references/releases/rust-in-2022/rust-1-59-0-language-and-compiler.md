# Rust 1.59.0 (2022-02-24): Language, Compiler and Internal Changes

## Language

- [Stabilize default arguments for const parameters and remove the ordering restriction for type and const parameters](https://github.com/rust-lang/rust/pull/90207/)
- [Stabilize destructuring assignment](https://github.com/rust-lang/rust/pull/90521/)
- [Relax private in public lint on generic bounds and where clauses of trait impls](https://github.com/rust-lang/rust/pull/90586/)
- [Stabilize asm! and global_asm! for x86, x86_64, ARM, Aarch64, and RISC-V](https://github.com/rust-lang/rust/pull/91728/)

## Compiler

- [Stabilize new symbol mangling format, leaving it opt-in (-Csymbol-mangling-version=v0)](https://github.com/rust-lang/rust/pull/90128/)
- [Emit LLVM optimization remarks when enabled with `-Cremark`](https://github.com/rust-lang/rust/pull/90833/)
- [Fix sparc64 ABI for aggregates with floating point members](https://github.com/rust-lang/rust/pull/91003/)
- [Warn when a `#[test]`-like built-in attribute macro is present multiple times.](https://github.com/rust-lang/rust/pull/91172/)
- [Add support for riscv64gc-unknown-freebsd](https://github.com/rust-lang/rust/pull/91284/)
- [Stabilize `-Z emit-future-incompat` as `--json future-incompat`](https://github.com/rust-lang/rust/pull/91535/)
- [Soft disable incremental compilation](https://github.com/rust-lang/rust/issues/94124)

This release disables incremental compilation, unless the user has explicitly
opted in via the newly added RUSTC_FORCE_INCREMENTAL=1 environment variable.
This is due to a known and relatively frequently occurring bug in incremental
compilation, which causes builds to issue internal compiler errors. This
particular bug is already fixed on nightly, but that fix has not yet rolled out
to stable and is deemed too risky for a direct stable backport.

As always, we encourage users to test with nightly and report bugs so that we
can track failures and fix issues earlier.

See [94124](https://github.com/rust-lang/rust/issues/94124) for more details.

## Internal Changes

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

- [Fix many cases of normalization-related ICEs](https://github.com/rust-lang/rust/pull/91255/)
- [Replace dominators algorithm with simple Lengauer-Tarjan](https://github.com/rust-lang/rust/pull/85013/)
- [Store liveness in interval sets for region inference](https://github.com/rust-lang/rust/pull/90637/)

- [Remove `in_band_lifetimes` from the compiler and standard library, in preparation for removing this
  unstable feature.](https://github.com/rust-lang/rust/issues/91867)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
