# `core::slice::GetDisjointMutIndex` trait

```rust
pub unsafe trait GetDisjointMutIndex: Clone
```

`core::slice::GetDisjointMutIndex`. Nightly-only: `get_disjoint_mut_helpers`.

A helper trait for `<[T]>::get_disjoint_mut()`.

## Safety

If `is_in_bounds()` returns `true` and `is_overlapping()` returns `false`,
it must be safe to index the slice with the indices.

## `is_in_bounds`

```rust
fn is_in_bounds(&self, len: usize) -> bool
```

Required. Nightly-only: `get_disjoint_mut_helpers`.

Returns `true` if `self` is in bounds for `len` slice elements.

## `is_overlapping`

```rust
fn is_overlapping(&self, other: &Self) -> bool
```

Required. Nightly-only: `get_disjoint_mut_helpers`.

Returns `true` if `self` overlaps with `other`.

Note that we don't consider zero-length ranges to overlap at the beginning or the end,
but do consider them to overlap in the middle.

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5767).
