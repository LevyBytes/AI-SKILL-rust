# `CStr`: `into_c_string`

```rust
pub fn into_c_string(self: Box<CStr>) -> CString
```

`impl CStr`. Stable since 1.20.0.

Converts a [`Box<CStr>`](../boxed/box-struct/box-struct.md) into a [`CString`](cstring-struct/cstring-struct.md) without copying or allocating.

## Examples

```rust
use std::ffi::{CStr, CString};

let boxed: Box<CStr> = Box::from(c"foo");
let c_string: CString = c"foo".to_owned();

assert_eq!(boxed.into_c_string(), c_string);
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L1233).
