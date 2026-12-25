# `OsString`: `into_string`

```rust
pub fn into_string(self) -> Result<String, OsString>
```

`impl OsString`. Stable since 1.0.0.

Converts the `OsString` into a [`String`](../../../../alloc/string/string-struct/string-struct.md) if it contains valid Unicode data.

On failure, ownership of the original `OsString` is returned.

## Examples

```rust
use std::ffi::OsString;

let os_string = OsString::from("foo");
let string = os_string.into_string();
assert_eq!(string, Ok(String::from("foo")));
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L235).
