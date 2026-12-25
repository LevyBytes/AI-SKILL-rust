# `PathBuf`: `push_trailing_sep` and `pop_trailing_sep`

## `push_trailing_sep`

```rust
pub fn push_trailing_sep(&mut self)
```

`impl PathBuf`. Nightly-only: `path_trailing_sep`.

Adds a trailing [separator](../separators-and-is-separator.md#main_separator) to the path.

This acts similarly to [`Path::with_trailing_sep`](../path-struct/building/trailing-separator.md#with_trailing_sep), but mutates the underlying `PathBuf`.

### Examples

```rust
#![feature(path_trailing_sep)]
use std::ffi::OsStr;
use std::path::PathBuf;

let mut p = PathBuf::from("dir");

assert!(!p.has_trailing_sep());
p.push_trailing_sep();
assert!(p.has_trailing_sep());
p.push_trailing_sep();
assert!(p.has_trailing_sep());

p = PathBuf::from("dir/");
p.push_trailing_sep();
assert_eq!(p.as_os_str(), OsStr::new("dir/"));
```

## `pop_trailing_sep`

```rust
pub fn pop_trailing_sep(&mut self)
```

`impl PathBuf`. Nightly-only: `path_trailing_sep`.

Removes a trailing [separator](../separators-and-is-separator.md#main_separator) from the path, if possible.

This acts similarly to [`Path::trim_trailing_sep`](../path-struct/building/trailing-separator.md#trim_trailing_sep), but mutates the underlying `PathBuf`.

### Examples

```rust
#![feature(path_trailing_sep)]
use std::ffi::OsStr;
use std::path::PathBuf;

let mut p = PathBuf::from("dir//");

assert!(p.has_trailing_sep());
assert_eq!(p.as_os_str(), OsStr::new("dir//"));
p.pop_trailing_sep();
assert!(!p.has_trailing_sep());
assert_eq!(p.as_os_str(), OsStr::new("dir"));
p.pop_trailing_sep();
assert!(!p.has_trailing_sep());
assert_eq!(p.as_os_str(), OsStr::new("dir"));

p = PathBuf::from("/");
assert!(p.has_trailing_sep());
p.pop_trailing_sep();
assert!(p.has_trailing_sep());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1508).
