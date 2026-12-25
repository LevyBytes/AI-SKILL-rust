# `OsString`: `as_os_str`

```rust
#[must_use]
pub fn as_os_str(&self) -> &OsStr
```

`impl OsString`. Stable since 1.0.0.

Converts to an [`OsStr`](../os-str-struct/os-str-struct.md) slice.

## Examples

```rust
use std::ffi::{OsString, OsStr};

let os_string = OsString::from("foo");
let os_str = OsStr::new("foo");
assert_eq!(os_string.as_os_str(), os_str);
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L196).
