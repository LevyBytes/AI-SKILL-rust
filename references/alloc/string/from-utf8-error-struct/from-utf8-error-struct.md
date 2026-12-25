# `std::string::FromUtf8Error` struct

`std::string::FromUtf8Error`, also `alloc::string::FromUtf8Error`.

```rust
pub struct FromUtf8Error { /* private fields */ }
```

Stable since 1.0.0.

A possible error value when converting a `String` from a UTF-8 byte vector.

This type is the error type for the [`from_utf8`](../string-struct/construction/from-utf8-and-from-utf8-unchecked.md#from_utf8) method on [`String`](../string-struct/string-struct.md). It
is designed in such a way to carefully avoid reallocations: the
[`into_bytes`](as-bytes-and-into-bytes.md#into_bytes) method will give back the byte vector that was used in the
conversion attempt.

The [`Utf8Error`](../../../core/str/utf8-error-struct.md) type provided by [`std::str`](../../../core/str/str-module.md) represents an error that may
occur when converting a slice of [`u8`](../../../core/primitive-types/integer-types/unsigned-types.md)s to a [`&str`](../../../core/primitive-types/str-type/str-type.md). In this sense, it's
an analogue to `FromUtf8Error`, and you can get one from a `FromUtf8Error`
through the [`utf8_error`](utf8-error.md) method.

## Examples

```rust
// some invalid bytes, in a vector
let bytes = vec![0, 159];

let value = String::from_utf8(bytes);

assert!(value.is_err());
assert_eq!(vec![0, 159], value.unwrap_err().into_bytes());
```

## Trait implementations

```rust
impl Debug for FromUtf8Error
impl StructuralPartialEq for FromUtf8Error
impl PartialEq for FromUtf8Error
impl Eq for FromUtf8Error
impl Clone for FromUtf8Error
impl Display for FromUtf8Error
impl Error for FromUtf8Error
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L391).
