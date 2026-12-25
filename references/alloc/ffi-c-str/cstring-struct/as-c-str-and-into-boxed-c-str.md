# `CString`: as a `CStr` with `as_c_str` and `into_boxed_c_str`

## `as_c_str`

```rust
#[must_use]
pub fn as_c_str(&self) -> &CStr
```

`impl CString`. Stable since 1.20.0.

Extracts a [`CStr`](../../../core/ffi/cstr-struct/cstr-struct.md) slice containing the entire string.

### Examples

```rust
use std::ffi::{CString, CStr};

let c_string = CString::from(c"foo");
let cstr = c_string.as_c_str();
assert_eq!(cstr,
           CStr::from_bytes_with_nul(b"foo\0").expect("we provided bytes that has one NUL byte exactly at the end, so CStr::from_bytes_with_nul should not fail"));
```

## `into_boxed_c_str`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_boxed_c_str(self) -> Box<CStr>
```

`impl CString`. Stable since 1.20.0.

Converts this `CString` into a boxed [`CStr`](../../../core/ffi/cstr-struct/cstr-struct.md).

### Examples

```rust
let c_string = c"foo".to_owned();
let boxed = c_string.into_boxed_c_str();
assert_eq!(boxed.to_bytes_with_nul(), b"foo\0");
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L591).
