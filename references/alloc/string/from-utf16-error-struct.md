# `std::string::FromUtf16Error` struct

```rust
pub struct FromUtf16Error { /* private fields */ }
```

`std::string::FromUtf16Error`, also `alloc::string::FromUtf16Error`. Stable since 1.0.0.

A possible error value when converting a `String` from a UTF-16 byte slice.

This type is the error type for the [`from_utf16`](string-struct/construction/from-utf16-and-from-utf16-lossy.md#from_utf16) method on [`String`](string-struct/string-struct.md).

## Examples

```rust
// 𝄞mu<invalid>ic
let v = &[0xD834, 0xDD1E, 0x006d, 0x0075,
          0xD800, 0x0069, 0x0063];

assert!(String::from_utf16(v).is_err());
```

## Trait implementations

```rust
impl Debug for FromUtf16Error
impl Display for FromUtf16Error
impl Error for FromUtf16Error
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L413).
