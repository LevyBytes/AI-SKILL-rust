# `CStr`: `FromBytesWithNulError`

```rust
pub enum FromBytesWithNulError {
    InteriorNul {
        position: usize,
    },
    NotNulTerminated,
}
```

`std::ffi::c_str::FromBytesWithNulError`, also `std::ffi::FromBytesWithNulError`, `core::ffi::c_str::FromBytesWithNulError`, `core::ffi::FromBytesWithNulError`. Stable since 1.64.0.

An error indicating that a nul byte was not in the expected position.

The slice used to create a [`CStr`](cstr-struct.md) must have one and only one nul byte,
positioned at the end.

This error is created by the [`CStr::from_bytes_with_nul`](from-bytes-with-nul.md#from_bytes_with_nul) method.
See its documentation for more.

## Examples

```rust
use std::ffi::{CStr, FromBytesWithNulError};

let _: FromBytesWithNulError = CStr::from_bytes_with_nul(b"f\0oo").unwrap_err();
```

## Variants

**`InteriorNul`**: Data provided contains an interior nul byte at byte `position`.

Field **`position: usize`**: The position of the interior nul byte.

**`NotNulTerminated`**: Data provided is not nul terminated.

## Trait implementations

```rust
impl Clone for FromBytesWithNulError
impl Copy for FromBytesWithNulError
impl StructuralPartialEq for FromBytesWithNulError
impl PartialEq for FromBytesWithNulError
impl Eq for FromBytesWithNulError
impl Debug for FromBytesWithNulError
impl Display for FromBytesWithNulError
impl Error for FromBytesWithNulError
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L129).
