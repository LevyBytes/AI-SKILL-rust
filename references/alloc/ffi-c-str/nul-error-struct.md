# `std::ffi::c_str::NulError` struct

```rust
pub struct NulError(/* private fields */);
```

`std::ffi::c_str::NulError`, also `std::ffi::NulError`, `alloc::ffi::c_str::NulError`, `alloc::ffi::NulError`. Stable since 1.64.0.

An error indicating that an interior nul byte was found.

While Rust strings may contain nul bytes in the middle, C strings
can't, as that byte would effectively truncate the string.

This error is created by the [`new`](cstring-struct/new-from-str-and-from-vec-unchecked.md#new) method on
[`CString`](cstring-struct/cstring-struct.md). See its documentation for more.

## Examples

```rust
use std::ffi::{CString, NulError};

let _: NulError = CString::new(b"f\0oo".to_vec()).unwrap_err();
```

## `nul_position`

```rust
#[must_use]
pub fn nul_position(&self) -> usize
```

`impl NulError`. Stable since 1.0.0.

Returns the position of the nul byte in the slice that caused
[`CString::new`](cstring-struct/new-from-str-and-from-vec-unchecked.md#new) to fail.

### Examples

```rust
use std::ffi::CString;

let nul_error = CString::new("foo\0bar").unwrap_err();
assert_eq!(nul_error.nul_position(), 3);

let nul_error = CString::new("foo bar\0").unwrap_err();
assert_eq!(nul_error.nul_position(), 7);
```

## `into_vec`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_vec(self) -> Vec<u8>
```

`impl NulError`. Stable since 1.0.0.

Consumes this error, returning the underlying vector of bytes which
generated the error in the first place.

### Examples

```rust
use std::ffi::CString;

let nul_error = CString::new("foo\0bar").unwrap_err();
assert_eq!(nul_error.into_vec(), b"foo\0bar");
```

## `From<NulError>` for `Error`

```rust
impl From<NulError> for Error {
    fn from(_: NulError) -> Error;
}
```

Stable since 1.0.0.

Converts a `crate::ffi::NulError` into a [`Error`](../../core/io/error-struct/error-struct.md).

## Trait implementations

```rust
impl Clone for NulError
impl StructuralPartialEq for NulError
impl PartialEq for NulError
impl Eq for NulError
impl Debug for NulError
impl Display for NulError
impl Error for NulError
impl From<NulError> for Error
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L133).
