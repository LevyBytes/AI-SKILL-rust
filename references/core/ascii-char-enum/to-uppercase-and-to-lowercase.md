# `Char`: `to_uppercase` and `to_lowercase`

## `to_uppercase`

```rust
#[must_use = "to uppercase the value in-place, use `make_uppercase()`"]
pub const fn to_uppercase(self) -> Self
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Makes a copy of the value in its upper case equivalent.

Letters 'a' to 'z' are mapped to 'A' to 'Z'.

To uppercase the value in-place, use [`make_uppercase`](make-uppercase-and-make-lowercase.md#make_uppercase).

### Examples

```rust
#![feature(ascii_char, ascii_char_variants)]
use std::ascii;

let lowercase_a = ascii::Char::SmallA;

assert_eq!(
    ascii::Char::CapitalA,
    lowercase_a.to_uppercase(),
);
```

## `to_lowercase`

```rust
#[must_use = "to lowercase the value in-place, use `make_lowercase()`"]
pub const fn to_lowercase(self) -> Self
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Makes a copy of the value in its lower case equivalent.

Letters 'A' to 'Z' are mapped to 'a' to 'z'.

To lowercase the value in-place, use [`make_lowercase`](make-uppercase-and-make-lowercase.md#make_lowercase).

### Examples

```rust
#![feature(ascii_char, ascii_char_variants)]
use std::ascii;

let uppercase_a = ascii::Char::CapitalA;

assert_eq!(
    ascii::Char::SmallA,
    uppercase_a.to_lowercase(),
);
```

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L582).
