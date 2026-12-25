# `slice`: `partial_sort_unstable_by_key`

```rust
pub fn partial_sort_unstable_by_key<K, F, R>(&mut self, range: R, f: F)
where
    F: FnMut(&T) -> K,
    K: Ord,
    R: RangeBounds<usize>,
```

`impl<T> [T]`. Nightly-only: `slice_partial_sort_unstable`.

Partially sorts the slice in ascending order with a key extraction function, **without**
preserving the initial order of equal elements.

Upon completion, for the specified range `start..end`, it's guaranteed that:

1. [Order of the three parts after the call](partial-sort-unstable.md).

[Equal elements may be reordered, also outside the range](partial-sort-unstable.md).

[In place, with its worst-case running time](partial-sort-unstable.md).

See the documentation of [`sort_unstable_by_key`](sort-unstable-by-key.md) for implementation notes.

## Panics

May panic if the implementation of [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) for `K` does not implement a total order, or if
the [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) implementation panics, or if the specified range is out of bounds.

## Examples

```rust
#![feature(slice_partial_sort_unstable)]

let mut v = [4i32, -5, 1, -3, 2];

// empty range at the beginning, nothing changed
v.partial_sort_unstable_by_key(0..0, |k| k.abs());
assert_eq!(v, [4, -5, 1, -3, 2]);

// empty range in the middle, partitioning the slice
v.partial_sort_unstable_by_key(2..2, |k| k.abs());
for i in 0..2 {
   assert!(v[i].abs() <= v[2].abs());
}
for i in 3..v.len() {
  assert!(v[2].abs() <= v[i].abs());
}

// single element range, same as select_nth_unstable
v.partial_sort_unstable_by_key(2..3, |k| k.abs());
for i in 0..2 {
   assert!(v[i].abs() <= v[2].abs());
}
for i in 3..v.len() {
  assert!(v[2].abs() <= v[i].abs());
}

// partial sort a subrange
v.partial_sort_unstable_by_key(1..4, |k| k.abs());
assert_eq!(&v[1..4], [2, -3, 4]);

// partial sort the whole range, same as sort_unstable
v.partial_sort_unstable_by_key(.., |k| k.abs());
assert_eq!(v, [1, 2, -3, 4, -5]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3465).
