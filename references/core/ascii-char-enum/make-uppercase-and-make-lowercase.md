# `Char`: `make_uppercase` and `make_lowercase`

## `make_uppercase`

```rust
pub const fn make_uppercase(&mut self)
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Converts this value to its upper case equivalent in-place.

Letters 'a' to 'z' are mapped to 'A' to 'Z'.

To return a new uppercased value without modifying the existing one, use
[`to_uppercase`](to-uppercase-and-to-lowercase.md#to_uppercase).

### Examples

```rust
#![feature(ascii_char, ascii_char_variants)]
use std::ascii;

let mut letter_a = ascii::Char::SmallA;

letter_a.make_uppercase();

assert_eq!(ascii::Char::CapitalA, letter_a);
```

## `make_lowercase`

```rust
pub const fn make_lowercase(&mut self)
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Converts this value to its lower case equivalent in-place.

Letters 'A' to 'Z' are mapped to 'a' to 'z'.

To return a new lowercased value without modifying the existing one, use
[`to_lowercase`](to-uppercase-and-to-lowercase.md#to_lowercase).

### Examples

```rust
#![feature(ascii_char, ascii_char_variants)]
use std::ascii;

let mut letter_a = ascii::Char::CapitalA;

letter_a.make_lowercase();

assert_eq!(ascii::Char::SmallA, letter_a);
```

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L664).
