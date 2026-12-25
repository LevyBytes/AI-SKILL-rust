# `Char`: `from_u8` and `from_u8_unchecked`

## `from_u8`

```rust
pub const fn from_u8(b: u8) -> Option<Self>
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Creates an ASCII character from the byte `b`,
or returns `None` if it's too large.

## `from_u8_unchecked`

```rust
pub const unsafe fn from_u8_unchecked(b: u8) -> Self
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Creates an ASCII character from the byte `b`,
without checking whether it's valid.

### Safety

`b` must be in `0..=127`, or else this is UB.

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L461).
