# `std::ops::RangeInclusive` struct

`std::ops::RangeInclusive`, also `std::range::legacy::RangeInclusive`, `core::ops::RangeInclusive`, `core::range::legacy::RangeInclusive`.

```rust
pub struct RangeInclusive<Idx> { /* private fields */ }
```

Stable since 1.26.0.

A range bounded inclusively below and above (`start..=end`).

The `RangeInclusive` `start..=end` contains all values with `x >= start`
and `x <= end`. It is empty unless `start <= end`.

This iterator is [fused](../../../iter/fused-iterator-trait.md), but the specific values of `start` and `end` after
iteration has finished are **unspecified** other than that [`.is_empty()`](is-empty.md)
will return `true` once no more values will be produced.

## Examples

The `start..=end` syntax is a `RangeInclusive`:

```rust
assert_eq!((3..=5), std::ops::RangeInclusive::new(3, 5));
assert_eq!(3 + 4 + 5, (3..=5).sum());
```

```rust
let arr = [0, 1, 2, 3, 4];
assert_eq!(arr[ ..  ], [0, 1, 2, 3, 4]);
assert_eq!(arr[ .. 3], [0, 1, 2      ]);
assert_eq!(arr[ ..=3], [0, 1, 2, 3   ]);
assert_eq!(arr[1..  ], [   1, 2, 3, 4]);
assert_eq!(arr[1.. 3], [   1, 2      ]);
assert_eq!(arr[1..=3], [   1, 2, 3   ]); // This is a `RangeInclusive`
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L362).
