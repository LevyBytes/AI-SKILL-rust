# `Char`: `eq_ignore_case`

```rust
pub const fn eq_ignore_case(self, other: Self) -> bool
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Checks that two values are a case-insensitive match.

This is equivalent to `to_lowercase(a) == to_lowercase(b)`.

## Examples

```rust
#![feature(ascii_char, ascii_char_variants)]
use std::ascii;

let lowercase_a = ascii::Char::SmallA;
let uppercase_a = ascii::Char::CapitalA;

assert!(lowercase_a.eq_ignore_case(uppercase_a));
```

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L635).
