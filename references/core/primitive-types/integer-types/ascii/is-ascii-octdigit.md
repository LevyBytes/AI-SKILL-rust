# `u8`: `is_ascii_octdigit`

```rust
#[must_use]
pub const fn is_ascii_octdigit(&self) -> bool
```

`impl u8`. Nightly-only: `is_ascii_octdigit`.

Checks if the value is an ASCII octal digit:
U+0030 '0' ..= U+0037 '7'.

## Examples

```rust
#![feature(is_ascii_octdigit)]

let uppercase_a = b'A';
let a = b'a';
let zero = b'0';
let seven = b'7';
let nine = b'9';
let percent = b'%';
let lf = b'\n';

assert!(!uppercase_a.is_ascii_octdigit());
assert!(!a.is_ascii_octdigit());
assert!(zero.is_ascii_octdigit());
assert!(seven.is_ascii_octdigit());
assert!(!nine.is_ascii_octdigit());
assert!(!percent.is_ascii_octdigit());
assert!(!lf.is_ascii_octdigit());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L998).
