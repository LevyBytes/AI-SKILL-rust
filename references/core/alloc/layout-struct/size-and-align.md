# `Layout`: reading `size`, `align` and `alignment`

## `size`

```rust
#[must_use]
pub const fn size(&self) -> usize
```

`impl Layout`. Stable since 1.28.0; const since 1.50.0.

The minimum size in bytes for a memory block of this layout.

## `align`

```rust
#[must_use = "this returns the minimum alignment, without modifying the layout"]
pub const fn align(&self) -> usize
```

`impl Layout`. Stable since 1.28.0; const since 1.50.0.

The minimum byte alignment for a memory block of this layout.

The returned alignment is guaranteed to be a power of two.

## `alignment`

```rust
#[must_use = "this returns the minimum alignment, without modifying the layout"]
pub const fn alignment(&self) -> Alignment
```

`impl Layout`. Nightly-only: `ptr_alignment_type`.

The minimum byte alignment for a memory block of this layout.

The returned alignment is guaranteed to be a power of two.

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L175).
