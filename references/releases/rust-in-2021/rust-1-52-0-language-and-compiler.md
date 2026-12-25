# Rust 1.52.0 (2021-05-06): Language, Compiler and Internal Only

## Language

- [Added the `unsafe_op_in_unsafe_fn` lint, which checks whether the unsafe code
  in an `unsafe fn` is wrapped in a `unsafe` block.](https://github.com/rust-lang/rust/pull/79208) This lint
  is allowed by default, and may become a warning or hard error in a
  future edition.
- [You can now cast mutable references to arrays to a pointer of the same type as
  the element.](https://github.com/rust-lang/rust/pull/81479)

## Compiler

- [Upgraded the default LLVM to LLVM 12.](https://github.com/rust-lang/rust/pull/81451)

Added tier 3\* support for the following targets.

- [`s390x-unknown-linux-musl`](https://github.com/rust-lang/rust/pull/82166)
- [`riscv32gc-unknown-linux-musl` & `riscv64gc-unknown-linux-musl`](https://github.com/rust-lang/rust/pull/82202)
- [`powerpc-unknown-openbsd`](https://github.com/rust-lang/rust/pull/82733)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
information on Rust's tiered platform support.

## Internal Only

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc and
related tools.

- [Check the result cache before the DepGraph when ensuring queries](https://github.com/rust-lang/rust/pull/81855)
- [Try fast_reject::simplify_type in coherence before doing full check](https://github.com/rust-lang/rust/pull/81744)
- [Only store a LocalDefId in some HIR nodes](https://github.com/rust-lang/rust/pull/81611)
- [Store HIR attributes in a side table](https://github.com/rust-lang/rust/pull/79519)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
