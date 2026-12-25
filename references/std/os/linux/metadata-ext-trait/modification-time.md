# `std::os::linux::fs::MetadataExt`: `st_mtime` and `st_mtime_nsec`

## `st_mtime`

```rust
fn st_mtime(&self) -> i64
```

Required. Stable since 1.8.0.

Returns the last modification time of the file, in seconds since Unix Epoch.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_mtime());
    Ok(())
}
```

## `st_mtime_nsec`

```rust
fn st_mtime_nsec(&self) -> i64
```

Required. Stable since 1.8.0.

Returns the last modification time of the file, in nanoseconds since [`st_mtime`](#st_mtime).

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_mtime_nsec());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/fs.rs#L247).
