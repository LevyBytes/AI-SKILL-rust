# `std::os::linux::fs::MetadataExt`: `st_atime` and `st_atime_nsec`

## `st_atime`

```rust
fn st_atime(&self) -> i64
```

Required. Stable since 1.8.0.

Returns the last access time of the file, in seconds since Unix Epoch.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_atime());
    Ok(())
}
```

## `st_atime_nsec`

```rust
fn st_atime_nsec(&self) -> i64
```

Required. Stable since 1.8.0.

Returns the last access time of the file, in nanoseconds since [`st_atime`](#st_atime).

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_atime_nsec());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/fs.rs#L209).
