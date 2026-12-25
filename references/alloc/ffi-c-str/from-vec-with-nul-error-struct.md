# `std::ffi::c_str::FromVecWithNulError` struct

```rust
pub struct FromVecWithNulError { /* private fields */ }
```

`std::ffi::c_str::FromVecWithNulError`, also `std::ffi::FromVecWithNulError`, `alloc::ffi::c_str::FromVecWithNulError`, `alloc::ffi::FromVecWithNulError`. Stable since 1.64.0.

An error indicating that a nul byte was not in the expected position.

The vector used to create a [`CString`](cstring-struct/cstring-struct.md) must have one and only one nul byte,
positioned at the end.

This error is created by the [`CString::from_vec_with_nul`](cstring-struct/from-vec-with-nul-and-unchecked-variant.md#from_vec_with_nul) method.
See its documentation for more.

## Examples

```rust
use std::ffi::{CString, FromVecWithNulError};

let _: FromVecWithNulError = CString::from_vec_with_nul(b"f\0oo".to_vec()).unwrap_err();
```

## `as_bytes`

```rust
#[must_use]
pub fn as_bytes(&self) -> &[u8]
```

`impl FromVecWithNulError`. Stable since 1.58.0.

Returns a slice of [`u8`](../../core/primitive-types/integer-types/unsigned-types.md)s bytes that were attempted to convert to a [`CString`](cstring-struct/cstring-struct.md).

### Examples

Basic usage:

```rust
use std::ffi::CString;

// Some invalid bytes in a vector
let bytes = b"f\0oo".to_vec();

let value = CString::from_vec_with_nul(bytes.clone());

assert_eq!(&bytes[..], value.unwrap_err().as_bytes());
```

## `into_bytes`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_bytes(self) -> Vec<u8>
```

`impl FromVecWithNulError`. Stable since 1.58.0.

Returns the bytes that were attempted to convert to a [`CString`](cstring-struct/cstring-struct.md).

This method is carefully constructed to avoid allocation. It will
consume the error, moving out the bytes, so that a copy of the bytes
does not need to be made.

### Examples

Basic usage:

```rust
use std::ffi::CString;

// Some invalid bytes in a vector
let bytes = b"f\0oo".to_vec();

let value = CString::from_vec_with_nul(bytes.clone());

assert_eq!(bytes, value.unwrap_err().into_bytes());
```

## Trait implementations

```rust
impl Clone for FromVecWithNulError
impl StructuralPartialEq for FromVecWithNulError
impl PartialEq for FromVecWithNulError
impl Eq for FromVecWithNulError
impl Debug for FromVecWithNulError
impl Display for FromVecWithNulError
impl Error for FromVecWithNulError
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L158).
