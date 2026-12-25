# `AsciiExt`: `to_ascii_uppercase` and `to_ascii_lowercase`

## `to_ascii_uppercase`

```rust
fn to_ascii_uppercase(&self) -> Self::Owned
```

Required. Stable since 1.0.0. Deprecated since 1.26.0: use inherent methods instead.

Makes a copy of the value in its ASCII upper case equivalent.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To uppercase the value in-place, use [`make_ascii_uppercase`](make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_uppercase).

To uppercase ASCII characters in addition to non-ASCII characters, use
[`str::to_uppercase`](../../alloc/str/to-uppercase.md).

### Note

This method is deprecated in favor of the identically-named
inherent methods on `u8`, `char`, `[u8]` and `str`.

## `to_ascii_lowercase`

```rust
fn to_ascii_lowercase(&self) -> Self::Owned
```

Required. Stable since 1.0.0. Deprecated since 1.26.0: use inherent methods instead.

Makes a copy of the value in its ASCII lower case equivalent.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To lowercase the value in-place, use [`make_ascii_lowercase`](make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_lowercase).

To lowercase ASCII characters in addition to non-ASCII characters, use
[`str::to_lowercase`](../../alloc/str/to-lowercase.md).

### Note

This method is deprecated in favor of the identically-named
inherent methods on `u8`, `char`, `[u8]` and `str`.

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ascii.rs#L77).
