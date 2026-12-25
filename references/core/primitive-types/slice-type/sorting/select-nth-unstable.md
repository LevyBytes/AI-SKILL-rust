# `slice`: `select_nth_unstable`

```rust
pub fn select_nth_unstable(&mut self, index: usize) -> (&mut [T], &mut T, &mut [T])
where
    T: Ord,
```

`impl<T> [T]`. Stable since 1.49.0.

Reorders the slice such that the element at `index` is at a sort-order position. All
elements before `index` will be `<=` to this value, and all elements after will be `>=` to
it.

This reordering is unstable (i.e. any element that compares equal to the nth element may end
up at that position), in-place (i.e.  does not allocate), and runs in *O*(*n*) time. This
function is also known as "kth element" in other libraries.

Returns a triple that partitions the reordered slice:

* The unsorted subslice before `index`, whose elements all satisfy `x <= self[index]`.

* The element at `index`.

* The unsorted subslice after `index`, whose elements all satisfy `x >= self[index]`.

## Current implementation

The current algorithm is an introselect implementation based on [ipnsort](https://github.com/Voultapher/sort-research-rs/tree/main/ipnsort) by Lukas Bergdoll
and Orson Peters, which is also the basis for [`sort_unstable`](sort-unstable.md). The fallback algorithm is
Median of Medians using Tukey's Ninther for pivot selection, which guarantees linear runtime
for all inputs.

## Panics

Panics when `index >= len()`, and so always panics on empty slices.

May panic if the implementation of [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) for `T` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order).

## Examples

```rust
let mut v = [-5i32, 4, 2, -3, 1];

// Find the items `<=` to the median, the median itself, and the items `>=` to it.
let (lesser, median, greater) = v.select_nth_unstable(2);

assert!(lesser == [-3, -5] || lesser == [-5, -3]);
assert_eq!(median, &mut 1);
assert!(greater == [4, 2] || greater == [2, 4]);

// We are only guaranteed the slice will be one of the following, based on the way we sort
// about the specified index.
assert!(v == [-3, -5, 1, 2, 4] ||
        v == [-5, -3, 1, 2, 4] ||
        v == [-3, -5, 1, 4, 2] ||
        v == [-5, -3, 1, 4, 2]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3529).
