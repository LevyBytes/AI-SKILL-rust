# `CString`: bytes that already end in nul with `from_vec_with_nul` and `from_vec_with_nul_unchecked`

## `from_vec_with_nul_unchecked`

```rust
#[must_use]
pub unsafe fn from_vec_with_nul_unchecked(v: Vec<u8>) -> Self
```

`impl CString`. Stable since 1.58.0.

Converts a [`Vec<u8>`](../../vec/vec-struct/vec-struct.md) to a [`CString`](cstring-struct.md) without checking the
invariants on the given [`Vec`](../../vec/vec-struct/vec-struct.md).

### Safety

The given [`Vec`](../../vec/vec-struct/vec-struct.md) **must** have one nul byte as its last element.
This means it cannot be empty nor have any other nul byte anywhere else.

### Example

```rust
use std::ffi::CString;
assert_eq!(
    unsafe { CString::from_vec_with_nul_unchecked(b"abc\0".to_vec()) },
    unsafe { CString::from_vec_unchecked(b"abc".to_vec()) }
);
```

## `from_vec_with_nul`

```rust
pub fn from_vec_with_nul(v: Vec<u8>) -> Result<Self, FromVecWithNulError>
```

`impl CString`. Stable since 1.58.0.

Attempts to convert a [`Vec<u8>`](../../vec/vec-struct/vec-struct.md) to a [`CString`](cstring-struct.md).

Runtime checks are present to ensure there is only one nul byte in the
[`Vec`](../../vec/vec-struct/vec-struct.md), its last element.

### Errors

If a nul byte is present and not the last element or no nul bytes
is present, an error will be returned.

### Examples

A successful conversion will produce the same result as [`CString::new`](new-from-str-and-from-vec-unchecked.md#new)
when called without the ending nul byte.

```rust
use std::ffi::CString;
assert_eq!(
    CString::from_vec_with_nul(b"abc\0".to_vec())
        .expect("we provided bytes that has one NUL byte exactly at the end, so CString::from_vec_with_nul should not fail"),
    c"abc".to_owned()
);
```

An incorrectly formatted [`Vec`](../../vec/vec-struct/vec-struct.md) will produce an error.

```rust
use std::ffi::{CString, FromVecWithNulError};
// Interior nul byte
let _: FromVecWithNulError = CString::from_vec_with_nul(b"a\0bc".to_vec()).unwrap_err();
// No nul byte
let _: FromVecWithNulError = CString::from_vec_with_nul(b"abc".to_vec()).unwrap_err();
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L643).
