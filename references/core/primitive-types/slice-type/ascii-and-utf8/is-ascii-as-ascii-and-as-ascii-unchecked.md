# `[u8]`: `is_ascii`, `as_ascii` and `as_ascii_unchecked`

## `is_ascii`

```rust
#[must_use]
pub const fn is_ascii(&self) -> bool
```

`impl [u8]`. Stable since 1.23.0; const since 1.74.0.

Checks if all bytes in this slice are within the ASCII range.

An empty slice returns `true`.

## `as_ascii`

```rust
#[must_use]
pub const fn as_ascii(&self) -> Option<&[Char]>
```

`impl [u8]`. Nightly-only: `ascii_char`.

If this slice [`is_ascii`](#is_ascii), returns it as a slice of
[ASCII characters](../../../ascii-char-enum/char-enum.md), otherwise returns `None`.

## `as_ascii_unchecked`

```rust
#[must_use]
pub const unsafe fn as_ascii_unchecked(&self) -> &[Char]
```

`impl [u8]`. Nightly-only: `ascii_char`.

Converts this slice of bytes into a slice of ASCII characters,
without checking whether they're valid.

### Safety

Every byte in the slice must be in `0..=127`, or else this is UB.

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/ascii.rs#L24).
