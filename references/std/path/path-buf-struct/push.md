# `PathBuf`: `push`

```rust
pub fn push<P: AsRef<Path>>(&mut self, path: P)
```

`impl PathBuf`. Stable since 1.0.0.

Extends `self` with `path`.

If `path` is absolute, it replaces the current path.

On Windows:

* if `path` has a root but no prefix (e.g., `\windows`), it
  replaces everything except for the prefix (if any) of `self`.
* if `path` has a prefix but no root, it replaces `self`.
* if `self` has a verbatim prefix (e.g. `\\?\C:\windows`)
  and `path` is not empty, the new path is normalized: all references
  to `.` and `..` are removed.

Consider using [`Path::join`](../path-struct/building/join.md) if you need a new `PathBuf` instead of
using this function on a cloned `PathBuf`.

## Examples

Pushing a relative path extends the existing path:

```rust
use std::path::PathBuf;

let mut path = PathBuf::from("/tmp");
path.push("file.bk");
assert_eq!(path, PathBuf::from("/tmp/file.bk"));
```

Pushing an absolute path replaces the existing path:

```rust
use std::path::PathBuf;

let mut path = PathBuf::from("/tmp");
path.push("/etc");
assert_eq!(path, PathBuf::from("/etc"));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1338).
