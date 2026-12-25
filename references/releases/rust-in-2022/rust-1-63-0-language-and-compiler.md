# Rust 1.63.0 (2022-08-11): Language, Compiler and Internal Changes

## Language

- [Remove migrate borrowck mode for pre-NLL errors.](https://github.com/rust-lang/rust/pull/95565/)
- [Modify MIR building to drop repeat expressions with length zero.](https://github.com/rust-lang/rust/pull/95953/)
- [Remove label/lifetime shadowing warnings.](https://github.com/rust-lang/rust/pull/96296/)
- [Allow explicit generic arguments in the presence of `impl Trait` args.](https://github.com/rust-lang/rust/pull/96868/)
- [Make `cenum_impl_drop_cast` warnings deny-by-default.](https://github.com/rust-lang/rust/pull/97652/)
- [Prevent unwinding when `-C panic=abort` is used regardless of declared ABI.](https://github.com/rust-lang/rust/pull/96959/)
- [lub: don't bail out due to empty binders.](https://github.com/rust-lang/rust/pull/97867/)

## Compiler

- [Stabilize the `bundle` native library modifier,](https://github.com/rust-lang/rust/pull/95818/) also removing the
  deprecated `static-nobundle` linking kind.
- [Add Apple WatchOS compile targets\*.](https://github.com/rust-lang/rust/pull/95243/)
- [Add a Windows application manifest to rustc-main.](https://github.com/rust-lang/rust/pull/96737/)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
   information on Rust's tiered platform support.

## Internal Changes

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

- [Prepare Rust for LLVM opaque pointers.](https://github.com/rust-lang/rust/pull/94214/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
