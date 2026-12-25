# `File`: `set_permissions`

```rust
pub fn set_permissions(&self, perm: Permissions) -> Result<()>
```

`impl File`. Stable since 1.16.0.

Changes the permissions on the underlying file.

## Platform-specific behavior

This function currently corresponds to the `fchmod` function on Unix and
the `SetFileInformationByHandle` function on Windows. Note that, this
[may change in the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

## Errors

This function will return an error if the user lacks permission change
attributes on the underlying file. It may also return an error in other
os-specific unspecified cases.

## Examples

```rust,no_run
fn main() -> std::io::Result<()> {
    use std::fs::File;

    let file = File::open("foo.txt")?;
    let mut perms = file.metadata()?.permissions();
    perms.set_readonly(true);
    file.set_permissions(perms)?;
    Ok(())
}
```

Note that this method alters the permissions of the underlying file,
even though it takes `&self` rather than `&mut self`.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1224).
