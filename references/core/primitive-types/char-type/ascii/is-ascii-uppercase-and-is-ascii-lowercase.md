# `char`: `is_ascii_uppercase` and `is_ascii_lowercase`

## `is_ascii_uppercase`

```rust
#[must_use]
pub const fn is_ascii_uppercase(&self) -> bool
```

`impl char`. Stable since 1.24.0; const since 1.47.0.

Checks if the value is an ASCII uppercase character:
U+0041 'A' ..= U+005A 'Z'.

### Examples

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

## `is_ascii_lowercase`

```rust
#[must_use]
pub const fn is_ascii_lowercase(&self) -> bool
```

`impl char`. Stable since 1.24.0; const since 1.47.0.

Checks if the value is an ASCII lowercase character:
U+0061 'a' ..= U+007A 'z'.

### Examples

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

assert!(!uppercase_a.is_ascii_lowercase());
assert!(!uppercase_g.is_ascii_lowercase());
assert!(a.is_ascii_lowercase());
assert!(g.is_ascii_lowercase());
assert!(!zero.is_ascii_lowercase());
assert!(!percent.is_ascii_lowercase());
assert!(!space.is_ascii_lowercase());
assert!(!lf.is_ascii_lowercase());
assert!(!esc.is_ascii_lowercase());
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L2113).
