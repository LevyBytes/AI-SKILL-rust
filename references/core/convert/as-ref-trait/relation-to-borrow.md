# `AsRef`: how it differs from `Borrow`

## Relation to `Borrow`

`AsRef` has the same signature as [`Borrow`](../../borrow-trait/borrow-trait-and-method.md#borrow), but [`Borrow`](../../borrow-trait/borrow-trait-and-method.md#borrow) is different in a few aspects:

- Unlike `AsRef`, [`Borrow`](../../borrow-trait/borrow-trait-and-method.md#borrow) has a blanket impl for any `T`, and can be used to accept either
  a reference or a value. (See also note on `AsRef`'s reflexibility below.)
- [`Borrow`](../../borrow-trait/borrow-trait-and-method.md#borrow) also requires that [`Hash`](../../hash/hash-trait/hash-macro.md), [`Eq`](../../cmp/eq-trait-and-derive.md) and [`Ord`](../../cmp/ord-trait/ord-trait-and-corollaries.md) for a borrowed value are
  equivalent to those of the owned value. For this reason, if you want to
  borrow only a single field of a struct you can implement `AsRef`, but not [`Borrow`](../../borrow-trait/borrow-trait-and-method.md#borrow).

**Note: This trait must not fail**. If the conversion can fail, use a
dedicated method which returns an [`Option<T>`](../../option/option-enum/option-enum.md) or a [`Result<T, E>`](../../result/result-enum/result-enum.md).

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L220).
