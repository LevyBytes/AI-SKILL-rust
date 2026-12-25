# `[u8]`: `eq_ignore_ascii_case`

```rust
#[must_use]
pub const fn eq_ignore_ascii_case(&self, other: &[u8]) -> bool
```

`impl [u8]`. Stable since 1.23.0; const since 1.89.0.

Checks that two slices are an ASCII case-insensitive match.

Same as `to_ascii_lowercase(a) == to_ascii_lowercase(b)`,
but without allocating and copying temporaries.

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/ascii.rs#L66).
