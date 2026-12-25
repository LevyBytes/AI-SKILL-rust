# `slice`: `sort_floats` on `[f32]` and `[f64]`

## `sort_floats`

```rust
pub fn sort_floats(&mut self)
```

`impl [f32]`. Nightly-only: `sort_floats`.

Sorts the slice of floats.

This sort is in-place (i.e. does not allocate), *O*(*n* \* log(*n*)) worst-case, and uses
the ordering defined by [`f32::total_cmp`](../../float-types/comparison-and-clamping/total-cmp.md).

### Current implementation

This uses the same sorting algorithm as [`sort_unstable_by`](sort-unstable-by.md).

### Examples

```rust
#![feature(sort_floats)]
let mut v = [2.6, -5e-8, f32::NAN, 8.29, f32::INFINITY, -1.0, 0.0, -f32::INFINITY, -0.0];

v.sort_floats();
let sorted = [-f32::INFINITY, -1.0, -5e-8, -0.0, 0.0, 2.6, 8.29, f32::INFINITY, f32::NAN];
assert_eq!(&v[..8], &sorted[..8]);
assert!(v[8].is_nan());
```

## `sort_floats` for `[f64]`

```rust
pub fn sort_floats(&mut self)
```

`impl [f64]`. Nightly-only: `sort_floats`.

Sorts the slice of floats.

This sort is in-place (i.e. does not allocate), *O*(*n* \* log(*n*)) worst-case, and uses
the ordering defined by [`f64::total_cmp`](../../float-types/comparison-and-clamping/total-cmp.md).

### Current implementation

This uses the same sorting algorithm as [`sort_unstable_by`](sort-unstable-by.md).

### Examples

```rust
#![feature(sort_floats)]
let mut v = [2.6, -5e-8, f64::NAN, 8.29, f64::INFINITY, -1.0, 0.0, -f64::INFINITY, -0.0];

v.sort_floats();
let sorted = [-f64::INFINITY, -1.0, -5e-8, -0.0, 0.0, 2.6, 8.29, f64::INFINITY, f64::NAN];
assert_eq!(&v[..8], &sorted[..8]);
assert!(v[8].is_nan());
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5542).
