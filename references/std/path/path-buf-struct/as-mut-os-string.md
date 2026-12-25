# `PathBuf`: `as_mut_os_string`

```rust
#[must_use]
pub fn as_mut_os_string(&mut self) -> &mut OsString
```

`impl PathBuf`. Stable since 1.70.0.

Yields a mutable reference to the underlying [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md) instance.

## Examples

```rust
use std::path::{Path, PathBuf};

let mut path = PathBuf::from("/foo");

path.push("bar");
assert_eq!(path, Path::new("/foo/bar"));

// OsString's `push` does not add a separator.
path.as_mut_os_string().push("baz");
assert_eq!(path, Path::new("/foo/barbaz"));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1779).
