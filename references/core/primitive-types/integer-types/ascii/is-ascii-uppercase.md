# `u8`: `is_ascii_uppercase`

```rust
#[must_use]
pub const fn is_ascii_uppercase(&self) -> bool
```

`impl u8`. Stable since 1.24.0; const since 1.47.0.

Checks if the value is an ASCII uppercase character:
U+0041 'A' ..= U+005A 'Z'.

## Examples

```rust
let uppercase_a = b'A';
let uppercase_g = b'G';
let a = b'a';
let g = b'g';
let zero = b'0';
let percent = b'%';
let space = b' ';
let lf = b'\n';
let esc = b'\x1b';

assert!(uppercase_a.is_ascii_uppercase());
assert!(uppercase_g.is_ascii_uppercase());
assert!(!a.is_ascii_uppercase());
assert!(!g.is_ascii_uppercase());
assert!(!zero.is_ascii_uppercase());
assert!(!percent.is_ascii_uppercase());
assert!(!space.is_ascii_uppercase());
assert!(!lf.is_ascii_uppercase());
assert!(!esc.is_ascii_uppercase());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L862).
