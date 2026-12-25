# `std::os::windows::fs`: `symlink_file`, `symlink_dir` and `junction_point`

## `symlink_file`

```rust
pub fn symlink_file<P: AsRef<Path>, Q: AsRef<Path>>(original: P, link: Q) -> Result<()>
```

`std::os::windows::fs::symlink_file`. Stable since 1.1.0.

Creates a new symlink to a non-directory file on the filesystem.

The `link` path will be a file symbolic link pointing to the `original`
path.

The `original` path should not be a directory or a symlink to a directory,
otherwise the symlink will be broken. Use [`symlink_dir`](#symlink_dir) for directories.

This function currently corresponds to [`CreateSymbolicLinkW`](https://docs.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createsymboliclinkw).
Note that this [may change in the future](../../../io/platform-specific-behavior.md#platform-specific-behavior).

### Examples

```rust,no_run
use std::os::windows::fs;

fn main() -> std::io::Result<()> {
    fs::symlink_file("a.txt", "b.txt")?;
    Ok(())
}
```

### Limitations

Windows treats symlink creation as a [privileged action](https://docs.microsoft.com/en-us/windows/security/threat-protection/security-policy-settings/create-symbolic-links),
therefore this function is likely to fail unless the user makes changes to
their system to permit symlink creation. Users can try enabling Developer
Mode, granting the `SeCreateSymbolicLinkPrivilege` privilege, or running
the process as an administrator.

## `symlink_dir`

```rust
pub fn symlink_dir<P: AsRef<Path>, Q: AsRef<Path>>(original: P, link: Q) -> Result<()>
```

`std::os::windows::fs::symlink_dir`. Stable since 1.1.0.

Creates a new symlink to a directory on the filesystem.

The `link` path will be a directory symbolic link pointing to the `original`
path.

The `original` path must be a directory or a symlink to a directory,
otherwise the symlink will be broken. Use [`symlink_file`](#symlink_file) for other files.

This function currently corresponds to [`CreateSymbolicLinkW`](https://docs.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createsymboliclinkw).
Note that this [may change in the future](../../../io/platform-specific-behavior.md#platform-specific-behavior).

### Examples

```rust,no_run
use std::os::windows::fs;

fn main() -> std::io::Result<()> {
    fs::symlink_dir("a", "b")?;
    Ok(())
}
```

### Limitations

Windows treats symlink creation as a [privileged action](https://docs.microsoft.com/en-us/windows/security/threat-protection/security-policy-settings/create-symbolic-links),
therefore this function is likely to fail unless the user makes changes to
their system to permit symlink creation. Users can try enabling Developer
Mode, granting the `SeCreateSymbolicLinkPrivilege` privilege, or running
the process as an administrator.

## `junction_point`

```rust
pub fn junction_point<P: AsRef<Path>, Q: AsRef<Path>>(original: P, link: Q) -> Result<()>
```

`std::os::windows::fs::junction_point`. Nightly-only: `junction_point`.

Creates a junction point.

The `link` path will be a directory junction pointing to the original path.
If `link` is a relative path then it will be made absolute prior to creating the junction point.
The `original` path must be a directory or a link to a directory, otherwise the junction point will be broken.

If either path is not a local file path then this will fail.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L857).
