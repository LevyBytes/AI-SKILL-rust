# `std::fs`: `metadata` and `symlink_metadata`

## `metadata`

```rust
pub fn metadata<P: AsRef<Path>>(path: P) -> Result<Metadata>
```

`std::fs::metadata`. Stable since 1.0.0.

Given a path, queries the file system to get information about a file,
directory, etc.

This function will traverse symbolic links to query information about the
destination file. To query metadata about the path itself without following
symbolic links, use [`symlink_metadata`](#symlink_metadata).

### Platform-specific behavior

This function currently corresponds to the `stat` function on Unix
and the `GetFileInformationByHandle` function on Windows.
Note that, this [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

### Errors

This function will return an error in the following situations, but is not
limited to just these cases:

* The user lacks permissions to perform `metadata` call on `path`.
* `path` does not exist.
* `path` is a symbolic link, but the destination file cannot be resolved.

### Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    let attr = fs::metadata("/some/file/path.txt")?;
    // inspect attr ...
    Ok(())
}
```

## `symlink_metadata`

```rust
pub fn symlink_metadata<P: AsRef<Path>>(path: P) -> Result<Metadata>
```

`std::fs::symlink_metadata`. Stable since 1.1.0.

Queries the metadata about a file without following symlinks.

This function will return the [`Metadata`](metadata-struct/metadata-struct.md) of the exact path without
traversing symbolic links to a resolved destination file. Using this function
on a path that is a file or directory (not a symbolic link) will behave the
same as [`metadata`](#metadata).

### Platform-specific behavior

This function currently corresponds to the `lstat` function on Unix
and the `GetFileInformationByHandle` function on Windows.
Note that, this [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

### Errors

This function will return an error in the following situations, but is not
limited to just these cases:

* The user lacks permissions to perform `metadata` call on `path`.
* `path` does not exist.

### Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    let attr = fs::symlink_metadata("/some/file/path.txt")?;
    // inspect attr ...
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2987).
