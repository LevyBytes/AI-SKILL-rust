# `std::bstr::ByteStr` struct and the `core::bstr` module

## `std::bstr::ByteStr` struct

```rust
#[repr(transparent)]
pub struct ByteStr(pub [u8]);
```

`std::bstr::ByteStr`, also `core::bstr::ByteStr`.

Nightly-only: `bstr`.

A wrapper for `&[u8]` representing a human-readable string that's conventionally, but not
always, UTF-8.

Unlike `&str`, this type permits non-UTF-8 contents, making it suitable for user input,
non-native filenames (as `Path` only supports native filenames), and other applications that
need to round-trip whatever data the user provides.

For an owned, growable byte string buffer, use
[`ByteString`](../../alloc/bstr/byte-string-struct.md).

`ByteStr` implements `Deref` to `[u8]`, so all methods available on `[u8]` are available on
`ByteStr`.

### Representation

A `&ByteStr` has the same representation as a `&str`. That is, a `&ByteStr` is a wide pointer
which includes a pointer to some bytes and a length.

### Trait implementations

The `ByteStr` type has a number of trait implementations, and in particular, defines equality
and comparisons between `&ByteStr`, `&str`, and `&[u8]`, for convenience.

The `Debug` implementation for `ByteStr` shows its bytes as a normal string, with invalid UTF-8
presented as hex escape sequences.

The `Display` implementation behaves as if the `ByteStr` were first lossily converted to a
`str`, with invalid UTF-8 presented as the Unicode replacement character (�).

## `core::bstr` module

Module `core::bstr`. Nightly-only: `bstr`.

The `ByteStr` type and trait implementations.

Source: [`bstr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/bstr/mod.rs#L44).
