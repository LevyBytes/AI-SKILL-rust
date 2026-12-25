# `std::ops::Try` trait

`std::ops::Try`, also `core::ops::Try`.

```rust
pub trait Try: FromResidual
```

Nightly-only: `try_trait_v2`; const is nightly-only: `const_try`.

The `?` operator and `try {}` blocks.

`try_*` methods typically involve a type implementing this trait.  For
example, the closures passed to [`Iterator::try_fold`](../../../iter/iterator-trait/folding/try-fold.md) and
[`Iterator::try_for_each`](../../../iter/iterator-trait/folding/try-for-each.md) must return such a type.

`Try` types are typically those containing two or more categories of values,
some subset of which are so commonly handled via early returns that it's
worth providing a terse (but still visible) syntax to make that easy.

This is most often seen for error handling with [`Result`](../../../result/result-enum/result-enum.md) and [`Option`](../../../option/option-enum/option-enum.md).
The quintessential implementation of this trait is on [`ControlFlow`](../control-flow-enum/control-flow-enum.md).

Source: [`try_trait.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/try_trait.rs#L133).
