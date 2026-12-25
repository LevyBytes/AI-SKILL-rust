# `std::os::unix::fs::MetadataExt`: `ctime` and `ctime_nsec`

## `ctime`

```rust
fn ctime(&self) -> i64
```

Required. Stable since 1.1.0.

Returns the last status change time of the file, in seconds since Unix Epoch.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let last_status_change_time = meta.ctime();
    Ok(())
}
```

## `ctime_nsec`

```rust
fn ctime_nsec(&self) -> i64
```

Required. Stable since 1.1.0.

Returns the last status change time of the file, in nanoseconds since [`ctime`](#ctime).

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let nano_last_status_change_time = meta.ctime_nsec();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L796).
