# Rust 1.56.0 (2021-10-21): Language, Compiler and Internal changes

## Language

- [The 2021 Edition is now stable.](https://github.com/rust-lang/rust/pull/88100)
  See [the edition guide](../../editions/rust-2021/rust-2021-release.md) for more details.
- [The pattern in `binding @ pattern` can now also introduce new bindings.](https://github.com/rust-lang/rust/pull/85305)
- [Union field access is permitted in `const fn`.](https://github.com/rust-lang/rust/pull/85769#issuecomment-854363720)

## Compiler

- [Upgrade to LLVM 13.](https://github.com/rust-lang/rust/pull/87570)
- [Support memory, address, and thread sanitizers on aarch64-unknown-freebsd.](https://github.com/rust-lang/rust/pull/88023)
- [Allow specifying a deployment target version for all iOS targets](https://github.com/rust-lang/rust/pull/87699)
- [Warnings can be forced on with `--force-warn`.](https://github.com/rust-lang/rust/pull/87472)
  This feature is primarily intended for usage by `cargo fix`, rather than end users.
- [Promote `aarch64-apple-ios-sim` to Tier 2\*.](https://github.com/rust-lang/rust/pull/87760)
- [Add `powerpc-unknown-freebsd` at Tier 3\*.](https://github.com/rust-lang/rust/pull/87370)
- [Add `riscv32imc-esp-espidf` at Tier 3\*.](https://github.com/rust-lang/rust/pull/87666)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
information on Rust's tiered platform support.

## Internal changes

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

- [LLVM is compiled with PGO in published x86_64-unknown-linux-gnu artifacts.](https://github.com/rust-lang/rust/pull/88069)
  This improves the performance of most Rust builds.
- [Unify representation of macros in internal data structures.](https://github.com/rust-lang/rust/pull/88019)
  This change fixes a host of bugs with the handling of macros by the compiler,
  as well as rustdoc.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
