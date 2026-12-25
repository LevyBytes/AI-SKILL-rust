# `OsString`: `into_boxed_os_str`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_boxed_os_str(self) -> Box<OsStr>
```

`impl OsString`. Stable since 1.20.0.

Converts this `OsString` into a boxed [`OsStr`](../os-str-struct/os-str-struct.md).

## Examples

```rust
use std::ffi::{OsString, OsStr};

let s = OsString::from("hello");

let b: Box<OsStr> = s.into_boxed_os_str();
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L546).
