# `u8`: comparison without case with `eq_ignore_ascii_case`

```rust
pub const fn eq_ignore_ascii_case(&self, other: &u8) -> bool
```

`impl u8`. Stable since 1.23.0; const since 1.52.0.

Checks that two values are an ASCII case-insensitive match.

This is equivalent to `to_ascii_lowercase(a) == to_ascii_lowercase(b)`.

## Examples

```rust
let lowercase_a = 97u8;
let uppercase_a = 65u8;

assert!(lowercase_a.eq_ignore_ascii_case(&uppercase_a));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L740).
