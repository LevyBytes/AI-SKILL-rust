# `Alignment`: `new` and `new_unchecked`

## `new`

```rust
pub const fn new(align: usize) -> Option<Self>
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

Creates an `Alignment` from a `usize`, or returns `None` if it's
not a power of two.

Note that `0` is not a power of two, nor a valid alignment.

## `new_unchecked`

```rust
pub const unsafe fn new_unchecked(align: usize) -> Self
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

Creates an `Alignment` from a power-of-two `usize`.

### Safety

`align` must be a power of two.

Equivalently, it must be `1 << exp` for some `exp` in `0..usize::BITS`.
It must *not* be zero.

Source: [`alignment.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/alignment.rs#L170).
