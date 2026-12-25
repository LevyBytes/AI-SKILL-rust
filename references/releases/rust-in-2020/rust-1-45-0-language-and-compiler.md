# Rust 1.45.0 (2020-07-16): Language, Compiler and Internals Only

## Language

- [Out of range float to int conversions using `as` has been defined as a saturating
  conversion.](https://github.com/rust-lang/rust/pull/71269/) This was previously undefined behaviour, but you can use the
   `{f64, f32}::to_int_unchecked` methods to continue using the current behaviour, which
   may be desirable in rare performance sensitive situations.
- [`mem::Discriminant<T>` now uses `T`'s discriminant type instead of always
  using `u64`.](https://github.com/rust-lang/rust/pull/70705/)
- [Function like procedural macros can now be used in expression, pattern, and  statement
  positions.](https://github.com/rust-lang/rust/pull/68717/) This means you can now use a function-like procedural macro
  anywhere you can use a declarative (`macro_rules!`) macro.

## Compiler

- [You can now override individual target features through the `target-feature`
  flag.](https://github.com/rust-lang/rust/pull/72094/) E.g. `-C target-feature=+avx2 -C target-feature=+fma` is now
  equivalent to `-C target-feature=+avx2,+fma`.
- [Added the `force-unwind-tables` flag.](https://github.com/rust-lang/rust/pull/69984/) This option allows
  rustc to always generate unwind tables regardless of panic strategy.
- [Added the `embed-bitcode` flag.](https://github.com/rust-lang/rust/pull/71716/) This codegen flag allows rustc
  to include LLVM bitcode into generated `rlib`s (this is on by default).
- [Added the `tiny` value to the `code-model` codegen flag.](https://github.com/rust-lang/rust/pull/72397/)
- [Added tier 3 support\* for the `mipsel-sony-psp` target.](https://github.com/rust-lang/rust/pull/72062/)
- [Added tier 3 support for the `thumbv7a-uwp-windows-msvc` target.](https://github.com/rust-lang/rust/pull/72133/)
- [Upgraded to LLVM 10.](https://github.com/rust-lang/rust/pull/67759/)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
information on Rust's tiered platform support.

## Internals Only

- [Make clippy a git subtree instead of a git submodule](https://github.com/rust-lang/rust/pull/70655/)
- [Unify the undo log of all snapshot types](https://github.com/rust-lang/rust/pull/69464/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
