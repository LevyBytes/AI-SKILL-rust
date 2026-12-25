# `[T]`: `sort_by_key`

```rust
pub fn sort_by_key<K, F>(&mut self, f: F)
where
    F: FnMut(&T) -> K,
    K: Ord
```

`impl<T> [T]`. Stable since 1.7.0.

Sorts the slice in ascending order with a key extraction function, preserving initial order
of equal elements.

This sort is stable (i.e., does not reorder equal elements) and *O*(*m* \* *n* \* log(*n*))
worst-case, where the key function is *O*(*m*).

If the implementation of [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) for `K` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), the function
may panic; even if the function exits normally, the resulting order of elements in the slice
is unspecified. See also the note on panicking below.

## Current implementation

[The algorithm, driftsort, and its running time](sort.md#current-implementation).

[How much auxiliary memory the sort allocates](sort.md#current-implementation).

## Panics

May panic if the implementation of [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) for `K` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), or if
the [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) implementation or the key-function `f` panics.

[All elements stay in the slice when the sort panics](sort.md#panics).

## Examples

```rust
let mut v = [4i32, -5, 1, -3, 2];

v.sort_by_key(|k| k.abs());
assert_eq!(v, [1, 2, -3, 4, -5]);
```

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L247).
