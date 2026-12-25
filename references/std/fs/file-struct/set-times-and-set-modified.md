# `File`: `set_times` and `set_modified`

## `set_times`

```rust
pub fn set_times(&self, times: FileTimes) -> Result<()>
```

`impl File`. Stable since 1.75.0.

Changes the timestamps of the underlying file.

### Platform-specific behavior

This function currently corresponds to the `futimens` function on Unix (falling back to
`futimes` on macOS before 10.13) and the `SetFileTime` function on Windows. Note that this
[may change in the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

On most platforms, including UNIX and Windows platforms, this function can also change the
timestamps of a directory. To get a `File` representing a directory in order to call
`set_times`, open the directory with `File::open` without attempting to obtain write
permission.

### Errors

This function will return an error if the user lacks permission to change timestamps on the
underlying file. It may also return an error in other os-specific unspecified cases.

This function may return an error if the operating system lacks support to change one or
more of the timestamps set in the `FileTimes` structure.

### Examples

```rust,no_run
fn main() -> std::io::Result<()> {
    use std::fs::{self, File, FileTimes};

    let src = fs::metadata("src")?;
    let dest = File::open("dest")?;
    let times = FileTimes::new()
        .set_accessed(src.accessed()?)
        .set_modified(src.modified()?);
    dest.set_times(times)?;
    Ok(())
}
```

## `set_modified`

```rust
pub fn set_modified(&self, time: SystemTime) -> Result<()>
```

`impl File`. Stable since 1.75.0.

Changes the modification time of the underlying file.

This is an alias for `set_times(FileTimes::new().set_modified(time))`.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1271).
