# `[T]`: `sort_by_cached_key`

```rust
pub fn sort_by_cached_key<K, F>(&mut self, f: F)
where
    F: FnMut(&T) -> K,
    K: Ord
```

`impl<T> [T]`. Stable since 1.34.0.

Sorts the slice in ascending order with a key extraction function, preserving initial order
of equal elements.

This sort is stable (i.e., does not reorder equal elements) and *O*(*m* \* *n* + *n* \*
log(*n*)) worst-case, where the key function is *O*(*m*).

During sorting, the key function is called at most once per element, by using temporary
storage to remember the results of key evaluation. The order of calls to the key function is
unspecified and may change in future versions of the standard library.

[Panic or unspecified order when `Ord` for `K` is no total order](sort-by-key.md).

For simple key functions (e.g., functions that are property accesses or basic operations),
[`sort_by_key`](sort-by-key.md) is likely to be faster.

## Current implementation

The current implementation is based on [instruction-parallel-network sort](https://github.com/Voultapher/sort-research-rs/tree/main/ipnsort) by Lukas
Bergdoll, which combines the fast average case of randomized quicksort with the fast worst
case of heapsort, while achieving linear time on fully sorted and reversed inputs. And
*O*(*k* \* log(*n*)) where *k* is the number of distinct elements in the input. It leverages
superscalar out-of-order execution capabilities commonly found in CPUs, to efficiently
perform the operation.

In the worst case, the algorithm allocates temporary storage in a `Vec<(K, usize)>` the
length of the slice.

## Panics

May panic if the implementation of [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) for `K` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), or if
the [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) implementation panics.

[All elements stay in the slice when the sort panics](sort.md#panics).

## Examples

```rust
let mut v = [4i32, -5, 1, -3, 2, 10];

// Strings are sorted by lexicographical order.
v.sort_by_cached_key(|k| k.to_string());
assert_eq!(v, [-3, -5, 1, 10, 2, 4]);
```

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L312).
