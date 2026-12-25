# `slice`: `partial_sort_unstable`

```rust
pub fn partial_sort_unstable<R>(&mut self, range: R)
where
    T: Ord,
    R: RangeBounds<usize>,
```

`impl<T> [T]`. Nightly-only: `slice_partial_sort_unstable`.

Partially sorts the slice in ascending order **without** preserving the initial order of equal elements.

Upon completion, for the specified range `start..end`, it's guaranteed that:

1. Every element in `self[..start]` is smaller than or equal to
2. Every element in `self[start..end]`, which is sorted, and smaller than or equal to
3. Every element in `self[end..]`.

This partial sort is unstable, meaning it may reorder equal elements in the specified range.
It may reorder elements outside the specified range as well, but the guarantees above still hold.

This partial sort is in-place (i.e., does not allocate), and *O*(*n* + *k* \* log(*k*)) worst-case,
where *n* is the length of the slice and *k* is the length of the specified range.

See the documentation of [`sort_unstable`](sort-unstable.md) for implementation notes.

## Panics

May panic if the implementation of [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) for `T` does not implement a total order, or if
the [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) implementation panics, or if the specified range is out of bounds.

## Examples

```rust
#![feature(slice_partial_sort_unstable)]

let mut v = [4, -5, 1, -3, 2];

// empty range at the beginning, nothing changed
v.partial_sort_unstable(0..0);
assert_eq!(v, [4, -5, 1, -3, 2]);

// empty range in the middle, partitioning the slice
v.partial_sort_unstable(2..2);
for i in 0..2 {
   assert!(v[i] <= v[2]);
}
for i in 3..v.len() {
  assert!(v[2] <= v[i]);
}

// single element range, same as select_nth_unstable
v.partial_sort_unstable(2..3);
for i in 0..2 {
   assert!(v[i] <= v[2]);
}
for i in 3..v.len() {
  assert!(v[2] <= v[i]);
}

// partial sort a subrange
v.partial_sort_unstable(1..4);
assert_eq!(&v[1..4], [-3, 1, 2]);

// partial sort the whole range, same as sort_unstable
v.partial_sort_unstable(..);
assert_eq!(v, [-5, -3, 1, 2, 4]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3323).
