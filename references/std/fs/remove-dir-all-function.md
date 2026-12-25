# `std::fs::remove_dir_all` function

```rust
pub fn remove_dir_all<P: AsRef<Path>>(path: P) -> Result<()>
```

`std::fs::remove_dir_all`. Stable since 1.0.0.

Removes a directory at this path, after removing all its contents. Use
carefully!

This function does **not** follow symbolic links and it will simply remove the
symbolic link itself.

## Platform-specific behavior

These implementation details [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

- "Unix-like": By default, this function currently corresponds to
`openat`, `fdopendir`, `unlinkat` and `lstat`
on Unix-family platforms, except where noted otherwise.
- "Windows": This function currently corresponds to `CreateFileW`,
`GetFileInformationByHandleEx`, `SetFileInformationByHandle`, and `NtCreateFile`.

### Time-of-check to time-of-use (TOCTOU) race conditions

See the [module-level TOCTOU explanation](fs-module.md#time-of-check-to-time-of-use-toctou).

On most platforms, `fs::remove_dir_all` protects against symlink TOCTOU races by default.
However, on the following platforms, this protection is not provided and the function should
not be used in security-sensitive contexts:

- **Miri**: Even when emulating targets where the underlying implementation will protect against
  TOCTOU races, Miri will not do so.
- **ESP-IDF**, **Horizon**, **PS Vita**, **QNX**, **Redox OS**, **VxWorks**: This function does
  not protect against TOCTOU races, as the underlying platform does not implement the required
  platform support to do so.

## Errors

See [`fs::remove_file`](remove-file-function.md) and [`fs::remove_dir`](remove-dir-function.md).

`remove_dir_all` will fail if [`remove_dir`](remove-dir-function.md) or [`remove_file`](remove-file-function.md) fail on *any* constituent
paths, *including* the root `path`. Consequently,

- The directory you are deleting *must* exist, meaning that this function is *not idempotent*.
- `remove_dir_all` will fail if the `path` is *not* a directory.

Consider ignoring the error if validating the removal is not required for your use case.

This function may return [`io::ErrorKind::DirectoryNotEmpty`](../../core/io/error-kind-enum/error-kind-enum.md) if the directory is concurrently
written into, which typically indicates some contents were removed but not all.
[`io::ErrorKind::NotFound`](../../core/io/error-kind-enum/error-kind-enum.md) is only returned if no removal occurs.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    fs::remove_dir_all("/some/dir")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L3500).
