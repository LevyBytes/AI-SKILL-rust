# `char`: `from_digit`

```rust
#[must_use]
pub const fn from_digit(num: u32, radix: u32) -> Option<char>
```

`impl char`. Stable since 1.52.0; const since 1.67.0.

Converts a digit in the given radix to a `char`.

[What a radix is, with common values](is-digit.md).

`from_digit()` will return `None` if the input is not a digit in
the given radix.

## Panics

Panics if given a radix larger than 36.

## Examples

Basic usage:

```rust
let c = char::from_digit(4, 10);

assert_eq!(Some('4'), c);

// Decimal 11 is a single digit in base 16
let c = char::from_digit(11, 16);

assert_eq!(Some('b'), c);
```

Returning `None` when the input is not a digit:

```rust
let c = char::from_digit(20, 10);

assert_eq!(None, c);
```

Passing a large radix, causing a panic:

```rust,should_panic
// this panics
let _c = char::from_digit(1, 37);
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L295).
