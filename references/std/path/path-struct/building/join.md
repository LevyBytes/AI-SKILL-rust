# `Path`: `join`

```rust
#[must_use]
pub fn join<P: AsRef<Path>>(&self, path: P) -> PathBuf
```

`impl Path`. Stable since 1.0.0.

Creates an owned [`PathBuf`](../../path-buf-struct/path-buf-struct.md) with `path` adjoined to `self`.

If `path` is absolute, it replaces the current path.

On Windows:

* if `path` has a root but no prefix (e.g., `\windows`), it
  replaces and returns everything except for the prefix (if any) of `self`.
* if `path` has a prefix but no root, `self` is ignored and `path` is returned.
* if `self` has a verbatim prefix (e.g. `\\?\C:\windows`)
  and `path` is not empty, the new path is normalized: all references
  to `.` and `..` are removed.

See [`PathBuf::push`](../../path-buf-struct/push.md) for more details on what it means to adjoin a path.

## Examples

```rust
use std::path::{Path, PathBuf};

assert_eq!(Path::new("/etc").join("passwd"), PathBuf::from("/etc/passwd"));
assert_eq!(Path::new("/etc").join("/bin/sh"), PathBuf::from("/bin/sh"));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3079).
