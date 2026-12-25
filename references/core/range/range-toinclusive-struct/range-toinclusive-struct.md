# `std::range::RangeToInclusive` struct

`std::range::RangeToInclusive`, also `core::range::RangeToInclusive`.

```rust
pub struct RangeToInclusive<Idx> {
    pub last: Idx,
}
```

Stable since 1.96.0.

A range only bounded inclusively above.

The `RangeToInclusive` contains all values with `x <= last`.
It cannot serve as an [`Iterator`](../../iter/iterator-trait/iterator-trait-and-item.md) because it doesn't have a starting point.

## Examples

```rust,standalone_crate
#![feature(new_range)]
assert_eq!((..=5), std::range::RangeToInclusive { last: 5 });
```

It does not have an [`IntoIterator`](../../iter/into-iterator-trait.md) implementation, so you can't use it in a
`for` loop directly. This won't compile:

```rust,compile_fail,E0277
// error[E0277]: the trait bound `std::range::RangeToInclusive<{integer}>:
// std::iter::Iterator` is not satisfied
for i in ..=5 {
    // ...
}
```

When used as a [slicing index](../../slice/slice-index-trait-and-output.md), `RangeToInclusive` produces a slice of all
array elements up to and including the index indicated by `last`.

```rust
let arr = [0, 1, 2, 3, 4];
assert_eq!(arr[ ..  ], [0, 1, 2, 3, 4]);
assert_eq!(arr[ .. 3], [0, 1, 2      ]);
assert_eq!(arr[ ..=3], [0, 1, 2, 3   ]); // This is a `RangeToInclusive`
assert_eq!(arr[1..  ], [   1, 2, 3, 4]);
assert_eq!(arr[1.. 3], [   1, 2      ]);
assert_eq!(arr[1..=3], [   1, 2, 3   ]);
```

## Edition notes

It is planned that the syntax  `..=last` will construct this
type in a future edition, but it does not do so today.

## Fields

- **`last: Idx`**: The upper bound of the range (inclusive)

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L665).
