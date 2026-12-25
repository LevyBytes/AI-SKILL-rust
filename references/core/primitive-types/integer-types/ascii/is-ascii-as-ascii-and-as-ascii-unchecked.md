# `u8`: testing for ASCII and converting to `ascii::Char` with `is_ascii`, `as_ascii` and `as_ascii_unchecked`

## `is_ascii`

```rust
#[must_use]
pub const fn is_ascii(&self) -> bool
```

`impl u8`. Stable since 1.23.0; const since 1.43.0.

Checks if the value is within the ASCII range.

### Examples

```rust
let ascii = 97u8;
let non_ascii = 150u8;

assert!(ascii.is_ascii());
assert!(!non_ascii.is_ascii());
```

## `as_ascii`

```rust
#[must_use]
pub const fn as_ascii(&self) -> Option<Char>
```

`impl u8`. Nightly-only: `ascii_char`.

If the value of this byte is within the ASCII range, returns it as an
[ASCII character](../../../ascii-char-enum/char-enum.md).  Otherwise, returns `None`.

## `as_ascii_unchecked`

```rust
#[must_use]
pub const unsafe fn as_ascii_unchecked(&self) -> Char
```

`impl u8`. Nightly-only: `ascii_char`.

Converts this byte to an [ASCII character](../../../ascii-char-enum/char-enum.md), without
checking whether or not it's valid.

### Safety

This byte must be valid ASCII, or else this is UB.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L635).
