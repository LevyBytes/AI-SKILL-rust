# `AsciiExt`: `eq_ignore_ascii_case`

```rust
fn eq_ignore_ascii_case(&self, other: &Self) -> bool
```

Required. Stable since 1.0.0. Deprecated since 1.26.0: use inherent methods instead.

Checks that two values are an ASCII case-insensitive match.

Same as `to_ascii_lowercase(a) == to_ascii_lowercase(b)`,
but without allocating and copying temporaries.

## Note

This method is deprecated in favor of the identically-named
inherent methods on `u8`, `char`, `[u8]` and `str`.

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ascii.rs#L109).
