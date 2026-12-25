# `slice`: `sort_unstable_by`

```rust
pub fn sort_unstable_by<F>(&mut self, compare: F)
where
    F: FnMut(&T, &T) -> Ordering,
```

`impl<T> [T]`. Stable since 1.20.0.

Sorts the slice in ascending order with a comparison function, **without** preserving the
initial order of equal elements.

This sort is unstable (i.e., may reorder equal elements), in-place (i.e., does not
allocate), and *O*(*n* \* log(*n*)) worst-case.

If the comparison function `compare` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), the function
may panic; even if the function exits normally, the resulting order of elements in the slice
is unspecified. See also the note on panicking below.

[Example of a comparison function that is no total order](../../../../alloc/slice/sort-by.md).

All original elements will remain in the slice and any possible modifications via interior
mutability are observed in the input. Same is true if `compare` panics.

## Current implementation

[The algorithm, ipnsort, and its running time](sort-unstable.md#current-implementation).

It is typically faster than stable sorting, except in a few special cases, e.g., when the
slice is partially sorted.

## Panics

May panic if the `compare` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), or if
the `compare` itself panics.

## Examples

```rust
let mut v = [4, -5, 1, -3, 2];
v.sort_unstable_by(|a, b| a.cmp(b));
assert_eq!(v, [-5, -3, 1, 2, 4]);

// reverse sorting
v.sort_unstable_by(|a, b| b.cmp(a));
assert_eq!(v, [4, 2, 1, -3, -5]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3201).
