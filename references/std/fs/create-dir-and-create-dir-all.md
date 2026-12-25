# `std::fs`: `create_dir` and `create_dir_all`

## `create_dir`

```rust
pub fn create_dir<P: AsRef<Path>>(path: P) -> Result<()>
```

`std::fs::create_dir`. Stable since 1.0.0.

Creates a new, empty directory at the provided path.

### Platform-specific behavior

This function currently corresponds to the `mkdir` function on Unix
and the `CreateDirectoryW` function on Windows.
Note that, this [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

**NOTE**: If a parent of the given path doesn't exist, this function will
return an error. To create a directory and all its missing parents at the
same time, use the [`create_dir_all`](#create_dir_all) function.

### Errors

This function will return an error in the following situations, but is not
limited to just these cases:

* User lacks permissions to create directory at `path`.
* A parent of the given path doesn't exist. (To create a directory and all
  its missing parents at the same time, use the [`create_dir_all`](#create_dir_all)
  function.)
* `path` already exists.

### Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    fs::create_dir("/some/dir")?;
    Ok(())
}
```

## `create_dir_all`

```rust
pub fn create_dir_all<P: AsRef<Path>>(path: P) -> Result<()>
```

`std::fs::create_dir_all`. Stable since 1.0.0.

Recursively create a directory and all of its parent components if they
are missing.

This function is not atomic. If it returns an error, any parent components it was able to create
will remain.

If the empty path is passed to this function, it always succeeds without
creating any directories.

### Platform-specific behavior

This function currently corresponds to multiple calls to the `mkdir`
function on Unix and the `CreateDirectoryW` function on Windows.

Note that, this [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

### Errors

The function will return an error if any directory specified in path does not exist and
could not be created. There may be other error conditions; see [`fs::create_dir`](#create_dir) for specifics.

Notable exception is made for situations where any of the directories
specified in the `path` could not be created as it was being created concurrently.
Such cases are considered to be successful. That is, calling `create_dir_all`
concurrently from multiple threads or processes is guaranteed not to fail
due to a race condition with itself.

### Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    fs::create_dir_all("/some/dir")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L3341).
