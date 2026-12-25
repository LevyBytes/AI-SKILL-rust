# `std::os::unix::fs`: `chown`, `fchown` and `lchown`

## `chown`

```rust
pub fn chown<P: AsRef<Path>>(dir: P, uid: Option<u32>, gid: Option<u32>) -> Result<()>
```

`std::os::unix::fs::chown`. Stable since 1.73.0.

Change the owner and group of the specified path.

Specifying either the uid or gid as `None` will leave it unchanged.

Changing the owner typically requires privileges, such as root or a specific capability.
Changing the group typically requires either being the owner and a member of the group, or
having privileges.

Be aware that changing owner clears the `suid` and `sgid` permission bits in most cases
according to POSIX, usually even if the user is root. The sgid is not cleared when
the file is non-group-executable. See: <https://www.man7.org/linux/man-pages/man2/chown.2.html>
This call may also clear file capabilities, if there was any.

If called on a symbolic link, this will change the owner and group of the link target. To
change the owner and group of the link itself, see [`lchown`](#lchown).

### Examples

```rust,ignore
use std::os::unix::fs;

fn main() -> std::io::Result<()> {
    fs::chown("/sandbox", Some(0), Some(0))?;
    Ok(())
}
```

## `fchown`

```rust
pub fn fchown<F: AsFd>(fd: F, uid: Option<u32>, gid: Option<u32>) -> Result<()>
```

`std::os::unix::fs::fchown`. Stable since 1.73.0.

Change the owner and group of the file referenced by the specified open file descriptor.

For semantics and required privileges, see [`chown`](#chown).

### Examples

```rust,ignore
use std::os::unix::fs;

fn main() -> std::io::Result<()> {
    let f = std::fs::File::open("/file")?;
    fs::fchown(&f, Some(0), Some(0))?;
    Ok(())
}
```

## `lchown`

```rust
pub fn lchown<P: AsRef<Path>>(dir: P, uid: Option<u32>, gid: Option<u32>) -> Result<()>
```

`std::os::unix::fs::lchown`. Stable since 1.73.0.

Change the owner and group of the specified path, without dereferencing symbolic links.

Identical to [`chown`](#chown), except that if called on a symbolic link, this will change the owner
and group of the link itself rather than the owner and group of the link target.

### Examples

```rust,ignore
use std::os::unix::fs;

fn main() -> std::io::Result<()> {
    fs::lchown("/symlink", Some(0), Some(0))?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L1160).
