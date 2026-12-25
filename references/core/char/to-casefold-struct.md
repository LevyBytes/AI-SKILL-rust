# `std::char::ToCasefold` struct

```rust
pub struct ToCasefold(/* private fields */);
```

`std::char::ToCasefold`, also `core::char::ToCasefold`. Nightly-only: `casefold`.

Returns an iterator that yields the case-folded equivalent of a `char`.

This `struct` is created by the [`to_casefold_unnormalized`](../primitive-types/char-type/letter-case/to-casefold-unnormalized.md) method on [`char`](../primitive-types/char-type/char-type.md). See
its documentation for more.

## Trait implementations

```rust
impl Debug for ToCasefold
impl Clone for ToCasefold
impl Iterator for ToCasefold
impl DoubleEndedIterator for ToCasefold
impl FusedIterator for ToCasefold
impl ExactSizeIterator for ToCasefold
impl TrustedLen for ToCasefold
impl Display for ToCasefold
```

Source: [`char`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/mod.rs#L522).
