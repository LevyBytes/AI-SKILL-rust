# `PathBuf`: `into_os_string` and `into_string`

## `into_os_string`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_os_string(self) -> OsString
```

`impl PathBuf`. Stable since 1.0.0.

Consumes the `PathBuf`, yielding its internal [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md) storage.

### Examples

```rust
use std::path::PathBuf;

let p = PathBuf::from("/the/head");
let os_str = p.into_os_string();
```

## `into_string`

```rust
pub fn into_string(self) -> Result<String, PathBuf>
```

`impl PathBuf`. Stable since 1.98.0.

Converts the `PathBuf` into a `String` if it contains valid Unicode data.

On failure, ownership of the original `PathBuf` is returned.

### Examples

```rust
use std::path::PathBuf;

let path_buf = PathBuf::from("foo");
let string = path_buf.into_string();
assert_eq!(string, Ok(String::from("foo")));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1796).
