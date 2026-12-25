# `[u8; N]`: `as_ascii` and `as_ascii_unchecked`

## `as_ascii`

```rust
#[must_use]
pub const fn as_ascii(&self) -> Option<&[Char; N]>
```

`impl<const N: usize> [u8; N]`. Nightly-only: `ascii_char`.

Converts this array of bytes into an array of ASCII characters,
or returns `None` if any of the characters is non-ASCII.

### Examples

```rust
#![feature(ascii_char)]

const HEX_DIGITS: [std::ascii::Char; 16] =
    *b"0123456789abcdef".as_ascii().unwrap();

assert_eq!(HEX_DIGITS[1].as_str(), "1");
assert_eq!(HEX_DIGITS[10].as_str(), "a");
```

## `as_ascii_unchecked`

```rust
#[must_use]
pub const unsafe fn as_ascii_unchecked(&self) -> &[Char; N]
```

`impl<const N: usize> [u8; N]`. Nightly-only: `ascii_char`.

Converts this array of bytes into an array of ASCII characters,
without checking whether they're valid.

### Safety

Every byte in the array must be in `0..=127`, or else this is UB.

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/ascii.rs#L21).
