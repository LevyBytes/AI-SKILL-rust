# `CString`: taking the buffer with `into_bytes` and `into_bytes_with_nul`

## `into_bytes`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_bytes(self) -> Vec<u8>
```

`impl CString`. Stable since 1.7.0.

Consumes the `CString` and returns the underlying byte buffer.

The returned buffer does **not** contain the trailing nul
terminator, and it is guaranteed to not have any interior nul
bytes.

### Examples

```rust
use std::ffi::CString;

let c_string = CString::from(c"foo");
let bytes = c_string.into_bytes();
assert_eq!(bytes, vec![b'f', b'o', b'o']);
```

## `into_bytes_with_nul`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_bytes_with_nul(self) -> Vec<u8>
```

`impl CString`. Stable since 1.7.0.

Equivalent to [`CString::into_bytes()`](#into_bytes) except that the
returned vector includes the trailing nul terminator.

### Examples

```rust
use std::ffi::CString;

let c_string = CString::from(c"foo");
let bytes = c_string.into_bytes_with_nul();
assert_eq!(bytes, vec![b'f', b'o', b'o', b'\0']);
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L507).
