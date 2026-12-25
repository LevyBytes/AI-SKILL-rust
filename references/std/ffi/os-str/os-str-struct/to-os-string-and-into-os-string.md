# `OsStr`: `to_os_string` and `into_os_string`

## `to_os_string`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn to_os_string(&self) -> OsString
```

`impl OsStr`. Stable since 1.0.0.

Copies the slice into an owned [`OsString`](../os-string-struct/os-string-struct.md).

### Examples

```rust
use std::ffi::{OsStr, OsString};

let os_str = OsStr::new("foo");
let os_string = os_str.to_os_string();
assert_eq!(os_string, OsString::from("foo"));
```

## `into_os_string`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_os_string(self: Box<Self>) -> OsString
```

`impl OsStr`. Stable since 1.20.0.

Converts a [`Box<OsStr>`](../../../../alloc/boxed/box-struct/box-struct.md) into an [`OsString`](../os-string-struct/os-string-struct.md) without copying or allocating.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L985).
