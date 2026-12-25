# `Path`: `has_trailing_sep`, `with_trailing_sep` and `trim_trailing_sep`

## `has_trailing_sep`

```rust
#[must_use]
pub fn has_trailing_sep(&self) -> bool
```

`impl Path`. Nightly-only: `path_trailing_sep`.

Checks whether the path ends in a trailing [separator](../../separators-and-is-separator.md#main_separator).

This is generally done to ensure that a path is treated as a directory, not a file,
although it does not actually guarantee that such a path is a directory on the underlying
file system.

Despite this behavior, two paths are still considered the same in Rust whether they have a
trailing separator or not.

### Examples

```rust
#![feature(path_trailing_sep)]
use std::path::Path;

assert!(Path::new("dir/").has_trailing_sep());
assert!(!Path::new("file.rs").has_trailing_sep());
```

## `with_trailing_sep`

```rust
#[must_use]
pub fn with_trailing_sep(&self) -> Cow<'_, Path>
```

`impl Path`. Nightly-only: `path_trailing_sep`.

Ensures that a path has a trailing [separator](../../separators-and-is-separator.md#main_separator),
allocating a [`PathBuf`](../../path-buf-struct/path-buf-struct.md) if necessary.

The resulting path will return true for [`has_trailing_sep`](#has_trailing_sep).

### Examples

```rust
#![feature(path_trailing_sep)]
use std::ffi::OsStr;
use std::path::Path;

assert_eq!(Path::new("dir//").with_trailing_sep().as_os_str(), OsStr::new("dir//"));
assert_eq!(Path::new("dir/").with_trailing_sep().as_os_str(), OsStr::new("dir/"));
assert!(!Path::new("dir").has_trailing_sep());
assert!(Path::new("dir").with_trailing_sep().has_trailing_sep());
```

## `trim_trailing_sep`

```rust
#[must_use]
pub fn trim_trailing_sep(&self) -> &Path
```

`impl Path`. Nightly-only: `path_trailing_sep`.

Trims a trailing [separator](../../separators-and-is-separator.md#main_separator) from a path, if possible.

The resulting path will return false for [`has_trailing_sep`](#has_trailing_sep) for
most paths.

Some paths, like `/`, cannot be trimmed in this way.

### Examples

```rust
#![feature(path_trailing_sep)]
use std::ffi::OsStr;
use std::path::Path;

assert_eq!(Path::new("dir//").trim_trailing_sep().as_os_str(), OsStr::new("dir"));
assert_eq!(Path::new("dir/").trim_trailing_sep().as_os_str(), OsStr::new("dir"));
assert_eq!(Path::new("dir").trim_trailing_sep().as_os_str(), OsStr::new("dir"));
assert_eq!(Path::new("/").trim_trailing_sep().as_os_str(), OsStr::new("/"));
assert_eq!(Path::new("//").trim_trailing_sep().as_os_str(), OsStr::new("//"));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2985).
