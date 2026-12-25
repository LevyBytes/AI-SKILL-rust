# `OsStr`: `slice_encoded_bytes`

```rust
pub fn slice_encoded_bytes<R: RangeBounds<usize>>(&self, range: R) -> &Self
```

`impl OsStr`. Nightly-only: `os_str_slice`.

Takes a substring based on a range that corresponds to the return value of
[`OsStr::as_encoded_bytes`](encoded-bytes.md#as_encoded_bytes).

The range's start and end must lie on valid `OsStr` boundaries.
A valid `OsStr` boundary is one of:

- The start of the string
- The end of the string
- Immediately before a valid non-empty UTF-8 substring
- Immediately after a valid non-empty UTF-8 substring

## Panics

Panics if `range` does not lie on valid `OsStr` boundaries or if it
exceeds the end of the string.

## Example

```rust
#![feature(os_str_slice)]

use std::ffi::OsStr;

let os_str = OsStr::new("foo=bar");
let bytes = os_str.as_encoded_bytes();
if let Some(index) = bytes.iter().position(|b| *b == b'=') {
    let key = os_str.slice_encoded_bytes(..index);
    let value = os_str.slice_encoded_bytes(index + 1..);
    assert_eq!(key, "foo");
    assert_eq!(value, "bar");
}
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1158).
