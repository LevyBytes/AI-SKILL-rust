# `std::fs`: `set_times` and `set_times_nofollow`

## `set_times`

```rust
pub fn set_times<P: AsRef<Path>>(path: P, times: FileTimes) -> Result<()>
```

`std::fs::set_times`. Stable since 1.99.0.

Changes the timestamps of the file or directory at the specified path.

This function will attempt to set the access and modification times
to the times specified. If the path refers to a symbolic link, this function
will follow the link and change the timestamps of the target file.

### Platform-specific behavior

This function currently corresponds to the `utimensat` function on Unix platforms, the
`setattrlist` function on Apple platforms, and the `SetFileTime` function on Windows.

### Errors

This function will return an error if the user lacks permission to change timestamps on the
target file or symlink. It may also return an error if the OS does not support it.

### Examples

```rust,no_run
use std::fs::{self, FileTimes};
use std::time::SystemTime;

fn main() -> std::io::Result<()> {
    let now = SystemTime::now();
    let times = FileTimes::new()
        .set_accessed(now)
        .set_modified(now);
    fs::set_times("foo.txt", times)?;
    Ok(())
}
```

## `set_times_nofollow`

```rust
pub fn set_times_nofollow<P: AsRef<Path>>(path: P, times: FileTimes) -> Result<()>
```

`std::fs::set_times_nofollow`. Stable since 1.99.0.

Changes the timestamps of the file or symlink at the specified path.

This function will attempt to set the access and modification times
to the times specified. Differ from `set_times`, if the path refers to a symbolic link,
this function will change the timestamps of the symlink itself, not the target file.

### Platform-specific behavior

This function currently corresponds to the `utimensat` function with `AT_SYMLINK_NOFOLLOW` on
Unix platforms, the `setattrlist` function with `FSOPT_NOFOLLOW` on Apple platforms, and the
`SetFileTime` function on Windows.

### Errors

This function will return an error if the user lacks permission to change timestamps on the
target file or symlink. It may also return an error if the OS does not support it.

### Examples

```rust,no_run
use std::fs::{self, FileTimes};
use std::time::SystemTime;

fn main() -> std::io::Result<()> {
    let now = SystemTime::now();
    let times = FileTimes::new()
        .set_accessed(now)
        .set_modified(now);
    fs::set_times_nofollow("symlink.txt", times)?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L470).
