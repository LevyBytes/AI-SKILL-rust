# `std::ops::RangeTo` struct

`std::ops::RangeTo`, also `std::range::RangeTo`, `core::ops::RangeTo`, `core::range::RangeTo`.

```rust
pub struct RangeTo<Idx> {
    pub end: Idx,
}
```

Stable since 1.0.0.

A range only bounded exclusively above (`..end`).

The `RangeTo` `..end` contains all values with `x < end`.
It cannot serve as an [`Iterator`](../../../iter/iterator-trait/iterator-trait-and-item.md) because it doesn't have a starting point.

## Examples

The `..end` syntax is a `RangeTo`:

```rust
assert_eq!((..5), std::ops::RangeTo { end: 5 });
```

It does not have an [`IntoIterator`](../../../iter/into-iterator-trait.md) implementation, so you can't use it in
a `for` loop directly. This won't compile:

```rust,compile_fail,E0277
// error[E0277]: the trait bound `std::ops::RangeTo<{integer}>:
// std::iter::Iterator` is not satisfied
for i in ..5 {
    // ...
}
```

When used as a [slicing index](../../../slice/slice-index-trait-and-output.md), `RangeTo` produces a slice of all array
elements before the index indicated by `end`.

```rust
let arr = [0, 1, 2, 3, 4];
assert_eq!(arr[ ..  ], [0, 1, 2, 3, 4]);
assert_eq!(arr[ .. 3], [0, 1, 2      ]); // This is a `RangeTo`
assert_eq!(arr[ ..=3], [0, 1, 2, 3   ]);
assert_eq!(arr[1..  ], [   1, 2, 3, 4]);
assert_eq!(arr[1.. 3], [   1, 2      ]);
assert_eq!(arr[1..=3], [   1, 2, 3   ]);
```

## Fields

- **`end: Idx`**: The upper bound of the range (exclusive).

## Trait implementations

```rust
impl<Idx: Clone> Clone for RangeTo<Idx>
impl<Idx: PartialEq> StructuralPartialEq for RangeTo<Idx>
impl<Idx: PartialEq> PartialEq for RangeTo<Idx>
impl<Idx: Copy> Copy for RangeTo<Idx>
impl<Idx: Eq> Eq for RangeTo<Idx>
impl<Idx: Hash> Hash for RangeTo<Idx>
impl<Idx: Debug> Debug for RangeTo<Idx>
impl<T> RangeBounds<T> for RangeTo<T>
impl<T> IntoBounds<T> for RangeTo<T>
impl<T> RangeBounds<T> for RangeTo<&T>
impl<T> OneSidedRange<T> for RangeTo<T> where Self: RangeBounds<T>
impl SliceIndex<ByteStr> for RangeTo<usize>
impl<T> SliceIndex<[T]> for RangeTo<usize>
impl SliceIndex<str> for RangeTo<usize>
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L286).
