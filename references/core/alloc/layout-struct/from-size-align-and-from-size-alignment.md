# `Layout`: building from a size and alignment with `from_size_align`, `from_size_alignment` and their unchecked forms

## `from_size_align`

```rust
pub const fn from_size_align(size: usize, align: usize) -> Result<Self, LayoutError>
```

`impl Layout`. Stable since 1.28.0; const since 1.50.0.

Constructs a `Layout` from a given `size` and `align`,
or returns `LayoutError` if any of the following conditions
are not met:

* `align` must not be zero,

* `align` must be a power of two,

* `size`, when rounded up to the nearest multiple of `align`,
  must not overflow `isize` (i.e., the rounded value must be
  less than or equal to `isize::MAX`).

## `from_size_alignment`

```rust
pub const fn from_size_alignment(
    size: usize,
    alignment: Alignment,
) -> Result<Self, LayoutError>
```

`impl Layout`. Nightly-only: `ptr_alignment_type`.

Constructs a `Layout` from a given `size` and `alignment`,
or returns `LayoutError` if any of the following conditions
are not met:

* `size`, when rounded up to the nearest multiple of `alignment`,
  must not overflow `isize` (i.e., the rounded value must be
  less than or equal to `isize::MAX`).

## `from_size_align_unchecked`

```rust
#[must_use]
pub const unsafe fn from_size_align_unchecked(size: usize, align: usize) -> Self
```

`impl Layout`. Stable since 1.28.0; const since 1.36.0.

Creates a layout, bypassing all checks.

### Safety

The arguments passed must meet the preconditions from
[`Layout::from_size_align`](#from_size_align).

## `from_size_alignment_unchecked`

```rust
#[must_use]
pub const unsafe fn from_size_alignment_unchecked(
    size: usize,
    alignment: Alignment,
) -> Self
```

`impl Layout`. Nightly-only: `ptr_alignment_type`.

Creates a layout, bypassing all checks.

### Safety

This function is unsafe as it does not verify the preconditions from
[`Layout::from_size_alignment`](#from_size_alignment).

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L59).
