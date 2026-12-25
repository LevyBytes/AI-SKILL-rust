# `ByteString` and `ByteStr`: `to_string`

## `to_string`

```rust
pub fn to_string(&self) -> Result<String, Utf8Error>
```

`impl ByteString`. Nightly-only: `bstr_to_string`.

Try to get a `String` representation of the `&ByteString`, if it is
valid UTF-8.

This method is named `to_string()` because we want `ByteString` to
implement `Display`, but the `ToString` trait has a blanket
implementation for types that implement `Display`, and the trait version
will use the Unicode replacement character rather than returning a
`Result` and allowing for the possibility of the content not being UTF-8.

## `to_string`

```rust
pub fn to_string(&self) -> Result<String, Utf8Error>
```

`impl ByteStr`. Nightly-only: `bstr_to_string`.

Try to get a `String` representation of the `&ByteStr`, if it is valid
UTF-8.

This method is named `to_string()` because we want `ByteStr` to
implement `Display`, but the `ToString` trait has a blanket
implementation for types that implement `Display`, and the trait version
will use the Unicode replacement character rather than returning a
`Result` and allowing for the possibility of the content not being UTF-8.

Source: [`bstr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/bstr.rs#L75).
