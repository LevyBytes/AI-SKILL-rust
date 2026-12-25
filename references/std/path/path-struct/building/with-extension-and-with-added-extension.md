# `Path`: `with_extension` and `with_added_extension`

## `with_extension`

```rust
pub fn with_extension<S: AsRef<OsStr>>(&self, extension: S) -> PathBuf
```

`impl Path`. Stable since 1.0.0.

Creates an owned [`PathBuf`](../../path-buf-struct/path-buf-struct.md) like `self` but with the given extension.

See [`PathBuf::set_extension`](../../path-buf-struct/set-extension.md) for more details.

### Examples

```rust
use std::path::Path;

let path = Path::new("foo.rs");
assert_eq!(path.with_extension("txt"), Path::new("foo.txt"));
assert_eq!(path.with_extension(""), Path::new("foo"));
```

Handling multiple extensions:

```rust
use std::path::Path;

let path = Path::new("foo.tar.gz");
assert_eq!(path.with_extension("xz"), Path::new("foo.tar.xz"));
assert_eq!(path.with_extension("").with_extension("txt"), Path::new("foo.txt"));
```

Adding an extension where one did not exist:

```rust
use std::path::Path;

let path = Path::new("foo");
assert_eq!(path.with_extension("rs"), Path::new("foo.rs"));
```

## `with_added_extension`

```rust
pub fn with_added_extension<S: AsRef<OsStr>>(&self, extension: S) -> PathBuf
```

`impl Path`. Stable since 1.91.0.

Creates an owned [`PathBuf`](../../path-buf-struct/path-buf-struct.md) like `self` but with the extension added.

See [`PathBuf::add_extension`](../../path-buf-struct/add-extension.md) for more details. The return value of
[`PathBuf::add_extension`](../../path-buf-struct/add-extension.md) is ignored, which means no extension
will be added to paths with no [`Path::file_name`](../splitting/file-name.md).

### Examples

```rust
use std::path::{Path, PathBuf};

let path = Path::new("foo.rs");
assert_eq!(path.with_added_extension("txt"), PathBuf::from("foo.rs.txt"));

let path = Path::new("foo.tar.gz");
assert_eq!(path.with_added_extension(""), PathBuf::from("foo.tar.gz"));
assert_eq!(path.with_added_extension("xz"), PathBuf::from("foo.tar.gz.xz"));
assert_eq!(path.with_added_extension("").with_added_extension("txt"), PathBuf::from("foo.tar.gz.txt"));

let path = Path::new("/");
assert_eq!(path.with_added_extension("gz"), PathBuf::from("/"));
let path = Path::new("/dir/");
assert_eq!(path.with_added_extension("gz"), PathBuf::from("/dir.gz"));
let path = Path::new("/dir/..");
assert_eq!(path.with_added_extension("gz"), PathBuf::from("/dir/.."));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3150).
