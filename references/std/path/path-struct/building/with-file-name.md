# `Path`: `with_file_name`

```rust
#[must_use]
pub fn with_file_name<S: AsRef<OsStr>>(&self, file_name: S) -> PathBuf
```

`impl Path`. Stable since 1.0.0.

Creates an owned [`PathBuf`](../../path-buf-struct/path-buf-struct.md) like `self` but with the given file name.

See [`PathBuf::set_file_name`](../../path-buf-struct/set-file-name.md) for more details.

## Examples

```rust
use std::path::{Path, PathBuf};

let path = Path::new("/tmp/foo.png");
assert_eq!(path.with_file_name("bar"), PathBuf::from("/tmp/bar"));
assert_eq!(path.with_file_name("bar.txt"), PathBuf::from("/tmp/bar.txt"));

let path = Path::new("/tmp");
assert_eq!(path.with_file_name("var"), PathBuf::from("/var"));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3107).
