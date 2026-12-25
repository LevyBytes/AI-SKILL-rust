# `[T]`: ASCII case copies with `to_ascii_uppercase` and `to_ascii_lowercase`

## `to_ascii_uppercase`

```rust
pub fn to_ascii_uppercase(&self) -> Vec<u8>
```

`impl [u8]`. Stable since 1.23.0.

Returns a vector containing a copy of this slice where each byte
is mapped to its ASCII upper case equivalent.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To uppercase the value in-place, use [`make_ascii_uppercase`](../../core/primitive-types/slice-type/ascii-and-utf8/make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_uppercase).

## `to_ascii_lowercase`

```rust
pub fn to_ascii_lowercase(&self) -> Vec<u8>
```

`impl [u8]`. Stable since 1.23.0.

Returns a vector containing a copy of this slice where each byte
is mapped to its ASCII lower case equivalent.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To lowercase the value in-place, use [`make_ascii_lowercase`](../../core/primitive-types/slice-type/ascii-and-utf8/make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_lowercase).

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L659).
