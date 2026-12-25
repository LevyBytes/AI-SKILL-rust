# `std::os::linux::fs::MetadataExt`: `st_ctime` and `st_ctime_nsec`

## `st_ctime`

```rust
fn st_ctime(&self) -> i64
```

Required. Stable since 1.8.0.

Returns the last status change time of the file, in seconds since Unix Epoch.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_ctime());
    Ok(())
}
```

## `st_ctime_nsec`

```rust
fn st_ctime_nsec(&self) -> i64
```

Required. Stable since 1.8.0.

Returns the last status change time of the file, in nanoseconds since [`st_ctime`](#st_ctime).

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_ctime_nsec());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/fs.rs#L285).
