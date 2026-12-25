# `AsciiExt`: `make_ascii_uppercase` and `make_ascii_lowercase`

## `make_ascii_uppercase`

```rust
fn make_ascii_uppercase(&mut self)
```

Required. Stable since 1.9.0. Deprecated since 1.26.0: use inherent methods instead.

Converts this type to its ASCII upper case equivalent in-place.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To return a new uppercased value without modifying the existing one, use
[`to_ascii_uppercase`](to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_uppercase).

### Note

This method is deprecated in favor of the identically-named
inherent methods on `u8`, `char`, `[u8]` and `str`.

## `make_ascii_lowercase`

```rust
fn make_ascii_lowercase(&mut self)
```

Required. Stable since 1.9.0. Deprecated since 1.26.0: use inherent methods instead.

Converts this type to its ASCII lower case equivalent in-place.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To return a new lowercased value without modifying the existing one, use
[`to_ascii_lowercase`](to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_lowercase).

### Note

This method is deprecated in favor of the identically-named
inherent methods on `u8`, `char`, `[u8]` and `str`.

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ascii.rs#L126).
