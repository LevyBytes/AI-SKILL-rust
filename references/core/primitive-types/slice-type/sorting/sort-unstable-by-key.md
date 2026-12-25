# `slice`: `sort_unstable_by_key`

```rust
pub fn sort_unstable_by_key<K, F>(&mut self, f: F)
where
    F: FnMut(&T) -> K,
    K: Ord,
```

`impl<T> [T]`. Stable since 1.20.0.

Sorts the slice in ascending order with a key extraction function, **without** preserving
the initial order of equal elements.

This sort is unstable (i.e., may reorder equal elements), in-place (i.e., does not
allocate), and *O*(*n* \* log(*n*)) worst-case.

[Panic or unspecified order when `Ord` for `K` is no total order](../../../../alloc/slice/sort-by-key.md).

[Example of a comparison function that is no total order](../../../../alloc/slice/sort-by.md).

All original elements will remain in the slice and any possible modifications via interior
mutability are observed in the input. Same is true if the implementation of [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) for `K` panics.

## Current implementation

[The algorithm, ipnsort, and its running time](sort-unstable.md#current-implementation).

It is typically faster than stable sorting, except in a few special cases, e.g., when the
slice is partially sorted.

## Panics

May panic if the implementation of [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) for `K` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), or if
the [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) implementation panics.

## Examples

```rust
let mut v = [4i32, -5, 1, -3, 2];

v.sort_unstable_by_key(|k| k.abs());
assert_eq!(v, [1, 2, -3, 4, -5]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3253).
