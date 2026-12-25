# `slice`: `partial_sort_unstable_by`

```rust
pub fn partial_sort_unstable_by<F, R>(&mut self, range: R, compare: F)
where
    F: FnMut(&T, &T) -> Ordering,
    R: RangeBounds<usize>,
```

`impl<T> [T]`. Nightly-only: `slice_partial_sort_unstable`.

Partially sorts the slice in ascending order with a comparison function, **without**
preserving the initial order of equal elements.

Upon completion, for the specified range `start..end`, it's guaranteed that:

1. [Order of the three parts after the call](partial-sort-unstable.md).

[Equal elements may be reordered, also outside the range](partial-sort-unstable.md).

[In place, with its worst-case running time](partial-sort-unstable.md).

See the documentation of [`sort_unstable_by`](sort-unstable-by.md) for implementation notes.

## Panics

May panic if the `compare` does not implement a total order, or if
the `compare` itself panics, or if the specified range is out of bounds.

## Examples

```rust
#![feature(slice_partial_sort_unstable)]

let mut v = [4, -5, 1, -3, 2];

// empty range at the beginning, nothing changed
v.partial_sort_unstable_by(0..0, |a, b| b.cmp(a));
assert_eq!(v, [4, -5, 1, -3, 2]);

// empty range in the middle, partitioning the slice
v.partial_sort_unstable_by(2..2, |a, b| b.cmp(a));
for i in 0..2 {
   assert!(v[i] >= v[2]);
}
for i in 3..v.len() {
  assert!(v[2] >= v[i]);
}

// single element range, same as select_nth_unstable
v.partial_sort_unstable_by(2..3, |a, b| b.cmp(a));
for i in 0..2 {
   assert!(v[i] >= v[2]);
}
for i in 3..v.len() {
  assert!(v[2] >= v[i]);
}

// partial sort a subrange
v.partial_sort_unstable_by(1..4, |a, b| b.cmp(a));
assert_eq!(&v[1..4], [2, 1, -3]);

// partial sort the whole range, same as sort_unstable
v.partial_sort_unstable_by(.., |a, b| b.cmp(a));
assert_eq!(v, [4, 2, 1, -3, -5]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3394).
