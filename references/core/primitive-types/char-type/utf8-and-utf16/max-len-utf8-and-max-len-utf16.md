# `char`: `MAX_LEN_UTF8` and `MAX_LEN_UTF16`

## `MAX_LEN_UTF8`

```rust
pub const MAX_LEN_UTF8: usize = 4
```

`impl char`. Stable since 1.93.0.

The maximum number of bytes required to [encode](encode-utf8-and-encode-utf16.md#encode_utf8) a `char` to
UTF-8 encoding.

## `MAX_LEN_UTF16`

```rust
pub const MAX_LEN_UTF16: usize = 2
```

`impl char`. Stable since 1.93.0.

The maximum number of two-byte units required to [encode](encode-utf8-and-encode-utf16.md#encode_utf16) a `char`
to UTF-16 encoding.

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L79).
