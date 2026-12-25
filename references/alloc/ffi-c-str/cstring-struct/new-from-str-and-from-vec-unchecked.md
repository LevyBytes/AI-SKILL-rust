# `CString`: adding a terminator with `new`, `FromStr` and `from_vec_unchecked`

## `new`

```rust
pub fn new<T: Into<Vec<u8>>>(t: T) -> Result<CString, NulError>
```

`impl CString`. Stable since 1.0.0.

Creates a new C-compatible string from a container of bytes.

This function will consume the provided data and use the
underlying bytes to construct a new string, ensuring that
there is a trailing 0 byte. This trailing 0 byte will be
appended by this function; the provided data should *not*
contain any 0 bytes in it.

### Examples

```rust,ignore
use std::ffi::CString;
use std::os::raw::c_char;

extern "C" { fn puts(s: *const c_char); }

let to_print = CString::new("Hello!").expect("we provided a string without NUL bytes, so CString::new should not fail");
unsafe {
    puts(to_print.as_ptr());
}
```

### Errors

This function will return an error if the supplied bytes contain an
internal 0 byte. The [`NulError`](../nul-error-struct.md) returned will contain the bytes as well as
the position of the nul byte.

## `from_vec_unchecked`

```rust
#[must_use]
pub unsafe fn from_vec_unchecked(v: Vec<u8>) -> Self
```

`impl CString`. Stable since 1.0.0.

Creates a C-compatible string by consuming a byte vector,
without checking for interior 0 bytes.

Trailing 0 byte will be appended by this function.

This method is equivalent to [`CString::new`](#new) except that no runtime
assertion is made that `v` contains no 0 bytes, and it requires an
actual byte vector, not anything that can be converted to one with Into.

### Safety

The caller must ensure `v` contains no nul bytes in its contents.

### Examples

```rust
use std::ffi::CString;

let raw = b"foo".to_vec();
unsafe {
    let c_string = CString::from_vec_unchecked(raw);
}
```

## `FromStr` for `CString`

```rust
impl FromStr for CString {
    fn from_str(s: &str) -> Result<Self, Self::Err>;
}
```

Stable since 1.85.0.

Converts a string `s` into a [`CString`](cstring-struct.md).

This method is equivalent to [`CString::new`](#new).

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L258).
