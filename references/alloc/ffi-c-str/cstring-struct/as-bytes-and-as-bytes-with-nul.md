# `CString`: borrowing the bytes with `as_bytes` and `as_bytes_with_nul`

## `as_bytes`

```rust
#[must_use]
pub fn as_bytes(&self) -> &[u8]
```

`impl CString`. Stable since 1.0.0.

Returns the contents of this `CString` as a slice of bytes.

The returned slice does **not** contain the trailing nul
terminator, and it is guaranteed to not have any interior nul
bytes. If you need the nul terminator, use
[`CString::as_bytes_with_nul`](#as_bytes_with_nul) instead.

### Examples

```rust
use std::ffi::CString;

let c_string = CString::from(c"foo");
let bytes = c_string.as_bytes();
assert_eq!(bytes, &[b'f', b'o', b'o']);
```

## `as_bytes_with_nul`

```rust
#[must_use]
pub fn as_bytes_with_nul(&self) -> &[u8]
```

`impl CString`. Stable since 1.0.0.

Equivalent to [`CString::as_bytes()`](#as_bytes) except that the
returned slice includes the trailing nul terminator.

### Examples

```rust
use std::ffi::CString;

let c_string = CString::from(c"foo");
let bytes = c_string.as_bytes_with_nul();
assert_eq!(bytes, &[b'f', b'o', b'o', b'\0']);
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L551).
