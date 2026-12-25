# `Permissions`: `readonly`

```rust
#[must_use = "call `set_readonly` to modify the readonly flag"]
pub fn readonly(&self) -> bool
```

`impl Permissions`. Stable since 1.0.0.

Returns `true` if these permissions describe a readonly (unwritable) file.

## Note

This function does not take Access Control Lists (ACLs), Unix group
membership and other nuances into account.
Therefore the return value of this function cannot be relied upon
to predict whether attempts to read or write the file will actually succeed.

## Windows

On Windows this returns [`FILE_ATTRIBUTE_READONLY`](https://docs.microsoft.com/en-us/windows/win32/fileio/file-attribute-constants).
If `FILE_ATTRIBUTE_READONLY` is set then writes to the file will fail
but the user may still have permission to change this flag. If
`FILE_ATTRIBUTE_READONLY` is *not* set then writes may still fail due
to lack of write permission.
The behavior of this attribute for directories depends on the Windows
version.

## Unix (including macOS)

On Unix-based platforms this checks if *any* of the owner, group or others
write permission bits are set. It does not consider anything else, including:

* Whether the current user is in the file's assigned group.
* Permissions granted by ACL.
* That `root` user can write to files that do not have any write bits set.
* Writable files on a filesystem that is mounted read-only.

The [`PermissionsExt`](../../os/unix/fs/permissions-ext-trait.md) trait gives direct access to the permission bits but
also does not read ACLs.

## Examples

```rust,no_run
use std::fs::File;

fn main() -> std::io::Result<()> {
    let mut f = File::create("foo.txt")?;
    let metadata = f.metadata()?;

    assert_eq!(false, metadata.permissions().readonly());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2542).
