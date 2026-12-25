# `CString`: `into_raw`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_raw(self) -> *mut c_char
```

`impl CString`. Stable since 1.4.0.

Consumes the `CString` and transfers ownership of the string to a C caller.

The pointer which this function returns must be returned to Rust and reconstituted using
[`CString::from_raw`](from-raw.md) to be properly deallocated. Specifically, one
should *not* use the standard C `free()` function to deallocate
this string.

Failure to call [`CString::from_raw`](from-raw.md) will lead to a memory leak.

The C side must **not** modify the length of the string (by writing a
nul byte somewhere inside the string or removing the final one) before
it makes it back into Rust using [`CString::from_raw`](from-raw.md). See the safety section
in [`CString::from_raw`](from-raw.md).

## Examples

```rust
use std::ffi::CString;

let c_string = CString::from(c"foo");

let ptr = c_string.into_raw();

unsafe {
    assert_eq!(b'f', *ptr as u8);
    assert_eq!(b'o', *ptr.add(1) as u8);
    assert_eq!(b'o', *ptr.add(2) as u8);
    assert_eq!(b'\0', *ptr.add(3) as u8);

    // retake pointer to free memory
    let _ = CString::from_raw(ptr);
}
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L459).
