# `[T]`: `sort`

```rust
pub fn sort(&mut self)
where
    T: Ord
```

`impl<T> [T]`. Stable since 1.0.0.

Sorts the slice in ascending order, preserving initial order of equal elements.

This sort is stable (i.e., does not reorder equal elements) and *O*(*n* \* log(*n*))
worst-case.

If the implementation of [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) for `T` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), the function
may panic; even if the function exits normally, the resulting order of elements in the slice
is unspecified. See also the note on panicking below.

When applicable, unstable sorting is preferred because it is generally faster than stable
sorting and it doesn't allocate auxiliary memory. See
[`sort_unstable`](../../core/primitive-types/slice-type/sorting/sort-unstable.md). The exception are partially sorted slices, which
may be better served with `slice::sort`.

Sorting types that only implement [`PartialOrd`](../../core/cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md) such as [`f32`](../../core/primitive-types/float-types/f32-type.md) and [`f64`](../../core/primitive-types/float-types/f64-type.md) require
additional precautions. For example, `f32::NAN != f32::NAN`, which doesn't fulfill the
reflexivity requirement of [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md). By using an alternative comparison function with
`slice::sort_by` such as [`f32::total_cmp`](../../core/primitive-types/float-types/comparison-and-clamping/total-cmp.md) or [`f64::total_cmp`](../../core/primitive-types/float-types/comparison-and-clamping/total-cmp.md) that defines a [total
order](https://en.wikipedia.org/wiki/Total_order) users can sort slices containing floating-point values. Alternatively, if all values
in the slice are guaranteed to be in a subset for which [`PartialOrd::partial_cmp`](../../core/cmp/partial-ord-trait/partial-cmp.md) forms a
[total order](https://en.wikipedia.org/wiki/Total_order), it's possible to sort the slice with `sort_by(|a, b| a.partial_cmp(b).unwrap())`.

## Current implementation

The current implementation is based on [driftsort](https://github.com/Voultapher/driftsort) by Orson Peters and Lukas Bergdoll, which
combines the fast average case of quicksort with the fast worst case and partial run
detection of mergesort, achieving linear time on fully sorted and reversed inputs. On inputs
with k distinct elements, the expected time to sort the data is *O*(*n* \* log(*k*)).

The auxiliary memory allocation behavior depends on the input length. Short slices are
handled without allocation, medium sized slices allocate `self.len()` and beyond that it
clamps at `self.len() / 2`.

## Panics

May panic if the implementation of [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) for `T` does not implement a [total order](https://en.wikipedia.org/wiki/Total_order), or if
the [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) implementation itself panics.

All safe functions on slices preserve the invariant that even if the function panics, all
original elements will remain in the slice and any possible modifications via interior
mutability are observed in the input. This ensures that recovery code (for instance inside
of a `Drop` or following a `catch_unwind`) will still have access to all the original
elements. For instance, if the slice belongs to a `Vec`, the `Vec::drop` method will be able
to dispose of all contained elements.

## Examples

```rust
let mut v = [4, -5, 1, -3, 2];

v.sort();
assert_eq!(v, [-5, -3, 1, 2, 4]);
```

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L131).
