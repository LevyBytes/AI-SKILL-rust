# `std::fs::Dir` struct

`std::fs::Dir`.

```rust
pub struct Dir { /* private fields */ }
```

Nightly-only: `dirfd`.

An object providing access to a directory on the filesystem.

Directories are automatically closed when they go out of scope.  Errors detected
on closing are ignored by the implementation of `Drop`.

## Platform-specific behavior

On supported systems (including Windows and some UNIX-based OSes), this function acquires a
handle/file descriptor for the directory. This allows functions like [`Dir::open_file`](open-file-and-open-file-with.md#open_file) to
avoid [TOCTOU](../fs-module.md#time-of-check-to-time-of-use-toctou) errors when the directory itself is being moved.

On other systems, it stores an absolute path (see [`canonicalize()`](../canonicalize-function.md)). In the latter case, no
[TOCTOU](../fs-module.md#time-of-check-to-time-of-use-toctou) guarantees are made.

## Examples

Opens a directory and then a file inside it.

```rust,no_run
#![feature(dirfd)]
use std::{fs::Dir, io};

fn main() -> std::io::Result<()> {
    let dir = Dir::open("foo")?;
    let mut file = dir.open_file("bar.txt")?;
    let contents = io::read_to_string(file)?;
    assert_eq!(contents, "Hello, world!");
    Ok(())
}
```

## Trait implementations

```rust
impl Debug for Dir
impl AsRawHandle for Dir
impl IntoRawHandle for Dir
impl FromRawHandle for Dir
impl AsHandle for Dir
impl From<Dir> for OwnedHandle
impl From<OwnedHandle> for Dir
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L189).
