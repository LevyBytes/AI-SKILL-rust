# `char`: `is_ascii`, `as_ascii` and `as_ascii_unchecked`

## `is_ascii`

```rust
#[must_use]
pub const fn is_ascii(&self) -> bool
```

`impl char`. Stable since 1.23.0; const since 1.32.0.

Checks if the value is within the ASCII range.

### Examples

```rust
let ascii = 'a';
let non_ascii = '❤';

assert!(ascii.is_ascii());
assert!(!non_ascii.is_ascii());
```

## `as_ascii`

```rust
#[must_use]
pub const fn as_ascii(&self) -> Option<Char>
```

`impl char`. Nightly-only: `ascii_char`.

Returns `Some` if the value is within the ASCII range,
or `None` if it's not.

This is preferred to [`Self::is_ascii`](#is_ascii) when you're passing the value
along to something else that can take [`ascii::Char`](../../../ascii-char-enum/char-enum.md) rather than
needing to check again for itself whether the value is in ASCII.

## `as_ascii_unchecked`

```rust
#[must_use]
pub const unsafe fn as_ascii_unchecked(&self) -> Char
```

`impl char`. Nightly-only: `ascii_char`.

Converts this char into an [ASCII character](../../../ascii-char-enum/char-enum.md), without
checking whether it is valid.

### Safety

This char must be within the ASCII range, or else this is UB.

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1860).
