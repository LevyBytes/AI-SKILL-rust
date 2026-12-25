# `[u8]`: `make_ascii_uppercase` and `make_ascii_lowercase`

## `make_ascii_uppercase`

```rust
pub const fn make_ascii_uppercase(&mut self)
```

`impl [u8]`. Stable since 1.23.0; const since 1.84.0.

Converts this slice to its ASCII upper case equivalent in-place.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To return a new uppercased value without modifying the existing one, use
[`to_ascii_uppercase`](../../../../alloc/slice/to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_uppercase).

## `make_ascii_lowercase`

```rust
pub const fn make_ascii_lowercase(&mut self)
```

`impl [u8]`. Stable since 1.23.0; const since 1.84.0.

Converts this slice to its ASCII lower case equivalent in-place.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To return a new lowercased value without modifying the existing one, use
[`to_ascii_lowercase`](../../../../alloc/slice/to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_lowercase).

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/ascii.rs#L185).
