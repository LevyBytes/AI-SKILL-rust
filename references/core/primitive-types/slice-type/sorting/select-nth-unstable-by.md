# `slice`: `select_nth_unstable_by`

```rust
pub fn select_nth_unstable_by<F>(
    &mut self,
    index: usize,
    compare: F,
) -> (&mut [T], &mut T, &mut [T])
where
    F: FnMut(&T, &T) -> Ordering,
```

`impl<T> [T]`. Stable since 1.49.0.

Reorders the slice with a comparator function such that the element at `index` is at a
sort-order position. All elements before `index` will be `<=` to this value, and all
elements after will be `>=` to it, according to the comparator function.

[Unstable, in place and in *O*(*n*) time](select-nth-unstable.md).

Returns a triple partitioning the reordered slice:

* The unsorted subslice before `index`, whose elements all satisfy
  `compare(x, self[index]).is_le()`.

* The element at `index`.

* The unsorted subslice after `index`, whose elements all satisfy
  `compare(x, self[index]).is_ge()`.

## Current implementation

[The algorithm, an introselect based on ipnsort](select-nth-unstable.md#current-implementation).

## Panics

Panics when `index >= len()`, and so always panics on empty slices.

May panic if `compare` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order).

## Examples

```rust
let mut v = [-5i32, 4, 2, -3, 1];

// Find the items `>=` to the median, the median itself, and the items `<=` to it, by using
// a reversed comparator.
let (before, median, after) = v.select_nth_unstable_by(2, |a, b| b.cmp(a));

assert!(before == [4, 2] || before == [2, 4]);
assert_eq!(median, &mut 1);
assert!(after == [-3, -5] || after == [-5, -3]);

// We are only guaranteed the slice will be one of the following, based on the way we sort
// about the specified index.
assert!(v == [2, 4, 1, -5, -3] ||
        v == [2, 4, 1, -3, -5] ||
        v == [4, 2, 1, -5, -3] ||
        v == [4, 2, 1, -3, -5]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3594).
