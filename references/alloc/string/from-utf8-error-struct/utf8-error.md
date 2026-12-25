# `FromUtf8Error`: `utf8_error`

```rust
#[must_use]
pub fn utf8_error(&self) -> Utf8Error
```

`impl FromUtf8Error`. Stable since 1.0.0.

Fetch a `Utf8Error` to get more details about the conversion failure.

The [`Utf8Error`](../../../core/str/utf8-error-struct.md) type provided by [`std::str`](../../../core/str/str-module.md) represents an error that may
occur when converting a slice of [`u8`](../../../core/primitive-types/integer-types/unsigned-types.md)s to a [`&str`](../../../core/primitive-types/str-type/str-type.md). In this sense, it's
an analogue to `FromUtf8Error`. See its documentation for more details
on using it.

## Examples

```rust
// some invalid bytes, in a vector
let bytes = vec![0, 159];

let error = String::from_utf8(bytes).unwrap_err().utf8_error();

// the first byte is invalid here
assert_eq!(1, error.valid_up_to());
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2397).
