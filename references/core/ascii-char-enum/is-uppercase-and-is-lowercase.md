# `Char`: `is_uppercase` and `is_lowercase`

## `is_uppercase`

```rust
#[must_use]
pub const fn is_uppercase(self) -> bool
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Checks if the value is an uppercase character:
0x41 'A' ..= 0x5A 'Z'.

### Examples

```rust
#![feature(ascii_char, ascii_char_variants)]
use std::ascii;

let uppercase_a = ascii::Char::CapitalA;
let uppercase_g = ascii::Char::CapitalG;
let a = ascii::Char::SmallA;
let g = ascii::Char::SmallG;
let zero = ascii::Char::Digit0;
let percent = ascii::Char::PercentSign;
let space = ascii::Char::Space;
let lf = ascii::Char::LineFeed;
let esc = ascii::Char::Escape;

assert!(uppercase_a.is_uppercase());
assert!(uppercase_g.is_uppercase());
assert!(!a.is_uppercase());
assert!(!g.is_uppercase());
assert!(!zero.is_uppercase());
assert!(!percent.is_uppercase());
assert!(!space.is_uppercase());
assert!(!lf.is_uppercase());
assert!(!esc.is_uppercase());
```

## `is_lowercase`

```rust
#[must_use]
pub const fn is_lowercase(self) -> bool
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Checks if the value is a lowercase character:
0x61 'a' ..= 0x7A 'z'.

### Examples

```rust
#![feature(ascii_char, ascii_char_variants)]
use std::ascii;

let uppercase_a = ascii::Char::CapitalA;
let uppercase_g = ascii::Char::CapitalG;
let a = ascii::Char::SmallA;
let g = ascii::Char::SmallG;
let zero = ascii::Char::Digit0;
let percent = ascii::Char::PercentSign;
let space = ascii::Char::Space;
let lf = ascii::Char::LineFeed;
let esc = ascii::Char::Escape;

assert!(!uppercase_a.is_lowercase());
assert!(!uppercase_g.is_lowercase());
assert!(a.is_lowercase());
assert!(g.is_lowercase());
assert!(!zero.is_lowercase());
assert!(!percent.is_lowercase());
assert!(!space.is_lowercase());
assert!(!lf.is_lowercase());
assert!(!esc.is_lowercase());
```

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L765).
