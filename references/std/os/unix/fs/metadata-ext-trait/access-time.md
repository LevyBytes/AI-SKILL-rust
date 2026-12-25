# `std::os::unix::fs::MetadataExt`: `atime` and `atime_nsec`

## `atime`

```rust
fn atime(&self) -> i64
```

Required. Stable since 1.1.0.

Returns the last access time of the file, in seconds since Unix Epoch.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let last_access_time = meta.atime();
    Ok(())
}
```

## `atime_nsec`

```rust
fn atime_nsec(&self) -> i64
```

Required. Stable since 1.1.0.

Returns the last access time of the file, in nanoseconds since [`atime`](#atime).

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let nano_last_access_time = meta.atime_nsec();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L720).
