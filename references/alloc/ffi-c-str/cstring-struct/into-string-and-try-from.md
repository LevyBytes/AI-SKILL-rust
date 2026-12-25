# `CString`: conversion into `String` with `into_string` and `TryFrom`

## `into_string`

```rust
pub fn into_string(self) -> Result<String, IntoStringError>
```

`impl CString`. Stable since 1.7.0.

Converts the `CString` into a [`String`](../../string/string-struct/string-struct.md) if it contains valid UTF-8 data.

On failure, ownership of the original `CString` is returned.

### Examples

```rust
use std::ffi::CString;

let valid_utf8 = vec![b'f', b'o', b'o'];
let cstring = CString::new(valid_utf8).expect("we provided bytes that do not have a NUL byte, so CString::new should not fail");
assert_eq!(cstring.into_string().expect("we provided bytes that are valid UTF-8, so `into_string` should not fail"), "foo");

let invalid_utf8 = vec![b'f', 0xff, b'o', b'o'];
let cstring = CString::new(invalid_utf8).expect("we provided bytes that do not have a NUL byte, so CString::new should not fail");
let err = cstring.into_string().expect_err("we provided bytes that are invalid UTF-8, so `into_string` should fail");
assert_eq!(err.utf8_error().valid_up_to(), 1);
```

## `TryFrom<CString>` for `String`

```rust
impl TryFrom<CString> for String {
    fn try_from(value: CString) -> Result<Self, Self::Error>;
}
```

Stable since 1.85.0.

Converts a [`CString`](cstring-struct.md) into a [`String`](../../string/string-struct/string-struct.md) if it contains valid UTF-8 data.

This method is equivalent to [`CString::into_string`](#into_string).

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L482).
