# `Char`: `is_punctuation`

```rust
#[must_use]
pub const fn is_punctuation(self) -> bool
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Checks if the value is a punctuation or symbol character
(i.e. not alphanumeric, whitespace, or control):

- 0x21 ..= 0x2F `! " # $ % & ' ( ) * + , - . /`, or
- 0x3A ..= 0x40 `: ; < = > ? @`, or
- 0x5B ..= 0x60 `` [ \ ] ^ _ ` ``, or
- 0x7B ..= 0x7E `{ | } ~`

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

assert!(!uppercase_a.is_punctuation());
assert!(!uppercase_g.is_punctuation());
assert!(!a.is_punctuation());
assert!(!g.is_punctuation());
assert!(!zero.is_punctuation());
assert!(percent.is_punctuation());
assert!(!space.is_punctuation());
assert!(!lf.is_punctuation());
assert!(!esc.is_punctuation());
```

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L994).
