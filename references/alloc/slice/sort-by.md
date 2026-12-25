# `[T]`: `sort_by`

```rust
pub fn sort_by<F>(&mut self, compare: F)
where
    F: FnMut(&T, &T) -> Ordering
```

`impl<T> [T]`. Stable since 1.0.0.

Sorts the slice in ascending order with a comparison function, preserving initial order of
equal elements.

This sort is stable (i.e., does not reorder equal elements) and *O*(*n* \* log(*n*))
worst-case.

If the comparison function `compare` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), the function may
panic; even if the function exits normally, the resulting order of elements in the slice is
unspecified. See also the note on panicking below.

For example `|a, b| (a - b).cmp(a)` is a comparison function that is neither transitive nor
reflexive nor total, `a < b < c < a` with `a = 1, b = 2, c = 3`. For more information and
examples see the [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) documentation.

## Current implementation

[The algorithm, driftsort, and its running time](sort.md#current-implementation).

[How much auxiliary memory the sort allocates](sort.md#current-implementation).

## Panics

May panic if `compare` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), or if `compare` itself panics.

[All elements stay in the slice when the sort panics](sort.md#panics).

## Examples

```rust
let mut v = [4, -5, 1, -3, 2];
v.sort_by(|a, b| a.cmp(b));
assert_eq!(v, [-5, -3, 1, 2, 4]);

// reverse sorting
v.sort_by(|a, b| b.cmp(a));
assert_eq!(v, [4, 2, 1, -3, -5]);
```

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L192).
