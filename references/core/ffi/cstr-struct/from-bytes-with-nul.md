# `CStr`: `from_bytes_with_nul` and `from_bytes_with_nul_unchecked`

## `from_bytes_with_nul`

```rust
pub const fn from_bytes_with_nul(bytes: &[u8]) -> Result<&Self, FromBytesWithNulError>
```

`impl CStr`. Stable since 1.10.0; const since 1.72.0.

Creates a C string wrapper from a byte slice with exactly one nul
terminator.

This function will cast the provided `bytes` to a `CStr`
wrapper after ensuring that the byte slice is nul-terminated
and does not contain any interior nul bytes.

If the nul byte may not be at the end,
[`CStr::from_bytes_until_nul`](from-bytes-until-nul.md#from_bytes_until_nul) can be used instead.

### Examples

```rust
use std::ffi::CStr;

let cstr = CStr::from_bytes_with_nul(b"hello\0");
assert_eq!(cstr, Ok(c"hello"));
```

Creating a `CStr` without a trailing nul terminator is an error:

```rust
use std::ffi::{CStr, FromBytesWithNulError};

let cstr = CStr::from_bytes_with_nul(b"hello");
assert_eq!(cstr, Err(FromBytesWithNulError::NotNulTerminated));
```

Creating a `CStr` with an interior nul byte is an error:

```rust
use std::ffi::{CStr, FromBytesWithNulError};

let cstr = CStr::from_bytes_with_nul(b"he\0llo\0");
assert_eq!(cstr, Err(FromBytesWithNulError::InteriorNul { position: 2 }));
```

## `from_bytes_with_nul_unchecked`

```rust
#[must_use]
pub const unsafe fn from_bytes_with_nul_unchecked(bytes: &[u8]) -> &CStr
```

`impl CStr`. Stable since 1.10.0; const since 1.59.0.

Unsafely creates a C string wrapper from a byte slice.

This function will cast the provided `bytes` to a `CStr` wrapper without
performing any sanity checks.

### Safety

The provided slice **must** be nul-terminated and not contain any interior
nul bytes.

### Examples

```rust
use std::ffi::CStr;

let bytes = b"Hello world!\0";

let cstr = unsafe { CStr::from_bytes_with_nul_unchecked(bytes) };
assert_eq!(cstr.to_bytes_with_nul(), bytes);
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L359).
