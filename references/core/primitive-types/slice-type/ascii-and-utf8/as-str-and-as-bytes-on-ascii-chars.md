# `[ascii::Char]`: `as_str` and `as_bytes`

## `as_str`

```rust
pub const fn as_str(&self) -> &str
```

`impl [AsciiChar]`. Nightly-only: `ascii_char`.

Views this slice of ASCII characters as a UTF-8 `str`.

## `as_bytes` for `[AsciiChar]`

```rust
pub const fn as_bytes(&self) -> &[u8]
```

`impl [AsciiChar]`. Nightly-only: `ascii_char`.

Views this slice of ASCII characters as a slice of `u8` bytes.

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L1184).
