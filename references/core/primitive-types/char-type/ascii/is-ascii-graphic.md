# `char`: `is_ascii_graphic`

```rust
#[must_use]
pub const fn is_ascii_graphic(&self) -> bool
```

`impl char`. Stable since 1.24.0; const since 1.47.0.

Checks if the value is an ASCII graphic character
(i.e. not whitespace or control):
U+0021 '!' ..= U+007E '~'.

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

assert!(uppercase_a.is_ascii_graphic());
assert!(uppercase_g.is_ascii_graphic());
assert!(a.is_ascii_graphic());
assert!(g.is_ascii_graphic());
assert!(zero.is_ascii_graphic());
assert!(percent.is_ascii_graphic());
assert!(!space.is_ascii_graphic());
assert!(!lf.is_ascii_graphic());
assert!(!esc.is_ascii_graphic());
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L2363).
