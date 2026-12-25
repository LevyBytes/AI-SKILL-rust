# `char`: `is_digit`

```rust
pub const fn is_digit(self, radix: u32) -> bool
```

`impl char`. Stable since 1.0.0; const since 1.87.0.

Checks if a `char` is a digit in the given radix.

A 'radix' here is sometimes also called a 'base'. A radix of two
indicates a binary number, a radix of ten, decimal, and a radix of
sixteen, hexadecimal, to give some common values. Arbitrary
radices are supported.

Compared to [`is_numeric()`](../unicode-properties/is-alphabetic-is-numeric-and-is-alphanumeric.md#is_numeric), this function only recognizes the characters
`0-9`, `a-z` and `A-Z`.

'Digit' is defined to be only the following characters:

* `0-9`
* `a-z`
* `A-Z`

For a more comprehensive understanding of 'digit', see [`is_numeric()`](../unicode-properties/is-alphabetic-is-numeric-and-is-alphanumeric.md#is_numeric).

## Panics

Panics if given a radix smaller than 2 or larger than 36.

## Examples

Basic usage:

```rust
assert!('1'.is_digit(10));
assert!('f'.is_digit(16));
assert!(!'f'.is_digit(10));
```

Passing a large radix, causing a panic:

```rust,should_panic
// this panics
'1'.is_digit(37);
```

Passing a small radix, causing a panic:

```rust,should_panic
// this panics
'1'.is_digit(1);
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L350).
