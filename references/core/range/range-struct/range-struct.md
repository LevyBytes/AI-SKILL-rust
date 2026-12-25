# `std::range::Range` struct

`std::range::Range`, also `core::range::Range`.

```rust
pub struct Range<Idx> {
    pub start: Idx,
    pub end: Idx,
}
```

Stable since 1.96.0.

A (half-open) range bounded inclusively below and exclusively above.

The `Range` contains all values with `start <= x < end`.
It is empty if `start >= end`.

Note that this type is not suited to represent all possible ranges. For example, `Range<u8>`
cannot represent the range that covers all of `u8`. Use [`(Bound<T>, Bound<T>)`](../../ops/ranges/bound-enum/bound-enum.md) if you
need a type that can store an arbitrary range.

## Examples

```rust
use core::range::Range;

assert_eq!(Range::from(3..5), Range { start: 3, end: 5 });
assert_eq!(3 + 4 + 5, Range::from(3..6).into_iter().sum());
```

## Edition notes

It is planned that the syntax `start..end` will construct this
type in a future edition, but it does not do so today.

## Fields

- **`start: Idx`**: The lower bound of the range (inclusive).
- **`end: Idx`**: The upper bound of the range (exclusive).

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L72).
