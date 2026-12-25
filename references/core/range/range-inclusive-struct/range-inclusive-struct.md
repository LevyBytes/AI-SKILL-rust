# `std::range::RangeInclusive` struct

`std::range::RangeInclusive`, also `core::range::RangeInclusive`.

```rust
pub struct RangeInclusive<Idx> {
    pub start: Idx,
    pub last: Idx,
}
```

Stable since 1.95.0.

A range bounded inclusively below and above.

The `RangeInclusive` contains all values with `x >= start`
and `x <= last`. It is empty unless `start <= last`.

## Examples

```rust
use core::range::RangeInclusive;

assert_eq!(RangeInclusive::from(3..=5), RangeInclusive { start: 3, last: 5 });
assert_eq!(3 + 4 + 5, RangeInclusive::from(3..=5).into_iter().sum());
```

## Edition notes

It is planned that the syntax  `start..=last` will construct this
type in a future edition, but it does not do so today.

## Fields

- **`start: Idx`**: The lower bound of the range (inclusive).
- **`last: Idx`**: The upper bound of the range (inclusive).

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L252).
