# `Char`: `is_whitespace`

```rust
#[must_use]
pub const fn is_whitespace(self) -> bool
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Checks if the value is a whitespace character:
0x20 SPACE, 0x09 HORIZONTAL TAB, 0x0A LINE FEED,
0x0C FORM FEED, or 0x0D CARRIAGE RETURN.

Rust uses the WhatWG Infra Standard's [definition of ASCII
whitespace](https://infra.spec.whatwg.org/#ascii-whitespace). There are several other definitions in
wide use. For instance, [the POSIX locale](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap07.html#tag_07_03_01) includes
0x0B VERTICAL TAB as well as all the above characters,
but - from the very same specification - [the default rule for
"field splitting" in the Bourne shell](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html#tag_19_06_05) considers *only*
SPACE, HORIZONTAL TAB, and LINE FEED as whitespace.

If you are writing a program that will process an existing
file format, check what that format's definition of whitespace is
before using this function.

## Examples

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

assert!(!uppercase_a.is_whitespace());
assert!(!uppercase_g.is_whitespace());
assert!(!a.is_whitespace());
assert!(!g.is_whitespace());
assert!(!zero.is_whitespace());
assert!(!percent.is_whitespace());
assert!(space.is_whitespace());
assert!(lf.is_whitespace());
assert!(!esc.is_whitespace());
```

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L1084).
