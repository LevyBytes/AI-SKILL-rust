# `core::slice::SlicePattern` trait

```rust
pub trait SlicePattern
```

`core::slice::SlicePattern`. Nightly-only: `slice_pattern`.

Patterns in slices - currently, only used by `strip_prefix` and `strip_suffix`.  At a future
point, we hope to generalise `core::str::Pattern` (which at the time of writing is limited to
`str`) to slices, and then this trait will be replaced or abolished.

## `Item`

```rust
type Item
```

Required. Nightly-only: `slice_pattern`.

The element type of the slice being matched on.

## `as_slice`

```rust
fn as_slice(&self) -> &[Self::Item]
```

Required. Nightly-only: `slice_pattern`.

Currently, the consumers of `SlicePattern` need a slice.

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5672).
