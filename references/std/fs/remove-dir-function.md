# `std::fs::remove_dir` function

```rust
pub fn remove_dir<P: AsRef<Path>>(path: P) -> Result<()>
```

`std::fs::remove_dir`. Stable since 1.0.0.

Removes an empty directory.

If you want to remove a directory that is not empty, as well as all
of its contents recursively, consider using [`remove_dir_all`](remove-dir-all-function.md)
instead.

## Platform-specific behavior

This function currently corresponds to the `rmdir` function on Unix
and the `RemoveDirectory` function on Windows.
Note that, this [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

## Errors

This function will return an error in the following situations, but is not
limited to just these cases:

* `path` doesn't exist.
* `path` isn't a directory.
* The user lacks permissions to remove the directory at the provided `path`.
* The directory isn't empty.

This function will only ever return an error of kind `NotFound` if the given
path does not exist. Note that the inverse is not true,
i.e. if a path does not exist, its removal may fail for a number of reasons,
such as insufficient permissions.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    fs::remove_dir("/some/dir")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L3434).
