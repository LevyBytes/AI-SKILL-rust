# `CStr`: `from_bytes_until_nul` and `FromBytesUntilNulError`

## `from_bytes_until_nul`

```rust
pub const fn from_bytes_until_nul(bytes: &[u8]) -> Result<&CStr, FromBytesUntilNulError>
```

`impl CStr`. Stable since 1.69.0; const since 1.69.0.

Creates a C string wrapper from a byte slice with any number of nuls.

This method will create a `CStr` from any byte slice that contains at
least one nul byte. Unlike with [`CStr::from_bytes_with_nul`](from-bytes-with-nul.md#from_bytes_with_nul), the caller
does not need to know where the nul byte is located.

If the first byte is a nul character, this method will return an
empty `CStr`. If multiple nul characters are present, the `CStr` will
end at the first one.

If the slice only has a single nul byte at the end, this method is
equivalent to [`CStr::from_bytes_with_nul`](from-bytes-with-nul.md#from_bytes_with_nul).

### Examples

```rust
use std::ffi::CStr;

let mut buffer = [0u8; 16];
unsafe {
    // Here we might call an unsafe C function that writes a string
    // into the buffer.
    let buf_ptr = buffer.as_mut_ptr();
    buf_ptr.write_bytes(b'A', 8);
}
// Attempt to extract a C nul-terminated string from the buffer.
let c_str = CStr::from_bytes_until_nul(&buffer[..]).unwrap();
assert_eq!(c_str.to_str().unwrap(), "AAAAAAAA");
```

## `FromBytesUntilNulError` struct

```rust
pub struct FromBytesUntilNulError(/* private fields */);
```

`std::ffi::c_str::FromBytesUntilNulError`, also `std::ffi::FromBytesUntilNulError`, `core::ffi::c_str::FromBytesUntilNulError`, `core::ffi::FromBytesUntilNulError`. Stable since 1.69.0.

An error indicating that no nul byte was present.

A slice used to create a [`CStr`](cstr-struct.md) must contain a nul byte somewhere
within the slice.

This error is created by the [`CStr::from_bytes_until_nul`](#from_bytes_until_nul) method.

### Trait implementations

```rust
impl Error for FromBytesUntilNulError
impl Clone for FromBytesUntilNulError
impl Copy for FromBytesUntilNulError
impl StructuralPartialEq for FromBytesUntilNulError
impl PartialEq for FromBytesUntilNulError
impl Eq for FromBytesUntilNulError
impl Debug for FromBytesUntilNulError
impl Display for FromBytesUntilNulError
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L306).
