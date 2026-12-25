# `char`: `eq_ignore_ascii_case`

```rust
pub const fn eq_ignore_ascii_case(&self, other: &char) -> bool
```

`impl char`. Stable since 1.23.0; const since 1.52.0.

Checks that two values are an ASCII case-insensitive match.

Equivalent to [`to_ascii_lowercase(a) == to_ascii_lowercase(b)`](to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_lowercase).

## Examples

```rust
let upper_a = 'A';
let lower_a = 'a';
let lower_z = 'z';

assert!(upper_a.eq_ignore_ascii_case(&lower_a));
assert!(upper_a.eq_ignore_ascii_case(&upper_a));
assert!(!upper_a.eq_ignore_ascii_case(&lower_z));
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1991).
