# `std::fs::remove_file` function

```rust
pub fn remove_file<P: AsRef<Path>>(path: P) -> Result<()>
```

`std::fs::remove_file`. Stable since 1.0.0.

Removes a file from the filesystem.

Note that there is no
guarantee that the file is immediately deleted (e.g., depending on
platform, other open file descriptors may prevent immediate removal).

## Platform-specific behavior

This function currently corresponds to the `unlink` function on Unix.
On Windows, `DeleteFile` is used or `CreateFileW` and `SetInformationByHandle` for readonly files.
Note that, this [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

## Errors

This function will return an error in the following situations, but is not
limited to just these cases:

* `path` points to a directory.
* The file doesn't exist.
* The user lacks permissions to remove the file.

This function will only ever return an error of kind `NotFound` if the given
path does not exist. Note that the inverse is not true,
i.e. if a path does not exist, its removal may fail for a number of reasons,
such as insufficient permissions.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    fs::remove_file("a.txt")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2945).
