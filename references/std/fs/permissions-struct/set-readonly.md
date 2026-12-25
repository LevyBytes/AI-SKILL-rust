# `Permissions`: `set_readonly`

```rust
pub fn set_readonly(&mut self, readonly: bool)
```

`impl Permissions`. Stable since 1.0.0.

Modifies the readonly flag for this set of permissions. If the
`readonly` argument is `true`, using the resulting `Permission` will
update file permissions to forbid writing. Conversely, if it's `false`,
using the resulting `Permission` will update file permissions to allow
writing.

This operation does **not** modify the files attributes. This only
changes the in-memory value of these attributes for this `Permissions`
instance. To modify the files attributes use the [`set_permissions`](../set-permissions-function.md)
function which commits these attribute changes to the file.

## Note

`set_readonly(false)` makes the file *world-writable* on Unix.
You can use the [`PermissionsExt`](../../os/unix/fs/permissions-ext-trait.md) trait on Unix to avoid this issue.

It also does not take Access Control Lists (ACLs) or Unix group
membership into account.

## Windows

On Windows this sets or clears [`FILE_ATTRIBUTE_READONLY`](https://docs.microsoft.com/en-us/windows/win32/fileio/file-attribute-constants).
If `FILE_ATTRIBUTE_READONLY` is set then writes to the file will fail
but the user may still have permission to change this flag. If
`FILE_ATTRIBUTE_READONLY` is *not* set then the write may still fail if
the user does not have permission to write to the file.

In Windows 7 and earlier this attribute prevents deleting empty
directories. It does not prevent modifying the directory contents.
On later versions of Windows this attribute is ignored for directories.

## Unix (including macOS)

On Unix-based platforms this sets or clears the write access bit for
the owner, group *and* others, equivalent to `chmod a+w <file>`
or `chmod a-w <file>` respectively. The latter will grant write access
to all users! You can use the [`PermissionsExt`](../../os/unix/fs/permissions-ext-trait.md) trait on Unix
to avoid this issue.

## Examples

```rust,no_run
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f = File::create("foo.txt")?;
    let metadata = f.metadata()?;
    let mut permissions = metadata.permissions();

    permissions.set_readonly(true);

    // filesystem doesn't change, only the in memory state of the
    // readonly permission
    assert_eq!(false, metadata.permissions().readonly());

    // just this particular `permissions`.
    assert_eq!(true, permissions.readonly());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2609).
