# `clippy::join_absolute_paths` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.76.0.

Message: calls to `Path::join` which will overwrite the original path

## What it does

Checks for calls to `Path::join` that start with a path separator (`\\` or `/`).

## Why is this bad?

If the argument to `Path::join` starts with a separator, it will overwrite
the original path. If this is intentional, prefer using `Path::new` instead.

Note the behavior is platform dependent. A leading `\\` will be accepted
on unix systems as part of the file name

See [`Path::join`](../../../std/path/path-struct/building/join.md)

## Example

```rust
# use std::path::{Path, PathBuf};
let path = Path::new("/bin");
let joined_path = path.join("/sh");
assert_eq!(joined_path, PathBuf::from("/sh"));
```

Use instead;

```rust
# use std::path::{Path, PathBuf};
let path = Path::new("/bin");

// If this was unintentional, remove the leading separator
let joined_path = path.join("sh");
assert_eq!(joined_path, PathBuf::from("/bin/sh"));

// If this was intentional, create a new path instead
let new = Path::new("/sh");
assert_eq!(new, PathBuf::from("/sh"));
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1679).
