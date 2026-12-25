# `Alignment`: `as_usize`, `as_nonzero_usize` and deprecated `as_nonzero`

## `as_usize`

```rust
pub const fn as_usize(self) -> usize
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

Returns the alignment as a [`usize`](../../primitive-types/integer-types/unsigned-types.md).

## `as_nonzero`

```rust
pub const fn as_nonzero(self) -> NonZero<usize>
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`. Deprecated since 1.96.0: renamed to `as_nonzero_usize`.

Returns the alignment as a [`NonZero<usize>`](../../num/non-zero-struct/non-zero-struct.md).

## `as_nonzero_usize`

```rust
pub const fn as_nonzero_usize(self) -> NonZero<usize>
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

Returns the alignment as a [`NonZero<usize>`](../../num/non-zero-struct/non-zero-struct.md).

Source: [`alignment.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/alignment.rs#L205).
