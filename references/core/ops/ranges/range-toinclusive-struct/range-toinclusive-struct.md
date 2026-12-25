# `std::ops::RangeToInclusive` struct

`std::ops::RangeToInclusive`, also `std::range::legacy::RangeToInclusive`, `core::ops::RangeToInclusive`, `core::range::legacy::RangeToInclusive`.

```rust
pub struct RangeToInclusive<Idx> {
    pub end: Idx,
}
```

Stable since 1.26.0.

A range only bounded inclusively above (`..=end`).

The `RangeToInclusive` `..=end` contains all values with `x <= end`.
It cannot serve as an [`Iterator`](../../../iter/iterator-trait/iterator-trait-and-item.md) because it doesn't have a starting point.

## Examples

The `..=end` syntax is a `RangeToInclusive`:

```rust
assert_eq!((..=5), std::ops::RangeToInclusive{ end: 5 });
```

It does not have an [`IntoIterator`](../../../iter/into-iterator-trait.md) implementation, so you can't use it in a
`for` loop directly. This won't compile:

```rust,compile_fail,E0277
// error[E0277]: the trait bound `std::ops::RangeToInclusive<{integer}>:
// std::iter::Iterator` is not satisfied
for i in ..=5 {
    // ...
}
```

When used as a [slicing index](../../../slice/slice-index-trait-and-output.md), `RangeToInclusive` produces a slice of all
array elements up to and including the index indicated by `end`.

```rust
let arr = [0, 1, 2, 3, 4];
assert_eq!(arr[ ..  ], [0, 1, 2, 3, 4]);
assert_eq!(arr[ .. 3], [0, 1, 2      ]);
assert_eq!(arr[ ..=3], [0, 1, 2, 3   ]); // This is a `RangeToInclusive`
assert_eq!(arr[1..  ], [   1, 2, 3, 4]);
assert_eq!(arr[1.. 3], [   1, 2      ]);
assert_eq!(arr[1..=3], [   1, 2, 3   ]);
```

## Fields

- **`end: Idx`**: The upper bound of the range (inclusive)

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L628).
