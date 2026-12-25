# `char`: `is_ascii_punctuation`

```rust
#[must_use]
pub const fn is_ascii_punctuation(&self) -> bool
```

`impl char`. Stable since 1.24.0; const since 1.47.0.

Checks if the value is an ASCII punctuation or symbol character
(i.e. not alphanumeric, whitespace, or control):

- U+0021 ..= U+002F `! " # $ % & ' ( ) * + , - . /`, or
- U+003A ..= U+0040 `: ; < = > ? @`, or
- U+005B ..= U+0060 ``[ \ ] ^ _ ` ``, or
- U+007B ..= U+007E `{ | } ~`

## Examples

```rust
let uppercase_a = 'A';
let uppercase_g = 'G';
let a = 'a';
let g = 'g';
let zero = '0';
let percent = '%';
let space = ' ';
let lf = '\n';
let esc = '\x1b';

assert!(!uppercase_a.is_ascii_punctuation());
assert!(!uppercase_g.is_ascii_punctuation());
assert!(!a.is_ascii_punctuation());
assert!(!g.is_ascii_punctuation());
assert!(!zero.is_ascii_punctuation());
assert!(percent.is_ascii_punctuation());
assert!(!space.is_ascii_punctuation());
assert!(!lf.is_ascii_punctuation());
assert!(!esc.is_ascii_punctuation());
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L2325).
