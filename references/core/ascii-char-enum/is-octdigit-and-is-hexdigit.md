# `Char`: `is_octdigit` and `is_hexdigit`

## `is_octdigit`

```rust
#[must_use]
pub const fn is_octdigit(self) -> bool
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Checks if the value is an octal digit:
0x30 '0' ..= 0x37 '7'.

### Examples

```rust
#![feature(ascii_char, ascii_char_variants)]

use std::ascii;

let uppercase_a = ascii::Char::CapitalA;
let a = ascii::Char::SmallA;
let zero = ascii::Char::Digit0;
let seven = ascii::Char::Digit7;
let eight = ascii::Char::Digit8;
let percent = ascii::Char::PercentSign;
let lf = ascii::Char::LineFeed;
let esc = ascii::Char::Escape;

assert!(!uppercase_a.is_octdigit());
assert!(!a.is_octdigit());
assert!(zero.is_octdigit());
assert!(seven.is_octdigit());
assert!(!eight.is_octdigit());
assert!(!percent.is_octdigit());
assert!(!lf.is_octdigit());
assert!(!esc.is_octdigit());
```

## `is_hexdigit`

```rust
#[must_use]
pub const fn is_hexdigit(self) -> bool
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Checks if the value is a hexadecimal digit:

- 0x30 '0' ..= 0x39 '9', or
- 0x41 'A' ..= 0x46 'F', or
- 0x61 'a' ..= 0x66 'f'.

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

assert!(uppercase_a.is_hexdigit());
assert!(!uppercase_g.is_hexdigit());
assert!(a.is_hexdigit());
assert!(!g.is_hexdigit());
assert!(zero.is_hexdigit());
assert!(!percent.is_hexdigit());
assert!(!space.is_hexdigit());
assert!(!lf.is_hexdigit());
assert!(!esc.is_hexdigit());
```

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L914).
