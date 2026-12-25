# `std::os::linux::fs::MetadataExt`: `st_mode`, `st_uid` and `st_gid`

## `st_mode`

```rust
fn st_mode(&self) -> u32
```

Required. Stable since 1.8.0.

Returns the file type and mode.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_mode());
    Ok(())
}
```

## `st_uid`

```rust
fn st_uid(&self) -> u32
```

Required. Stable since 1.8.0.

Returns the user ID of the file owner.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_uid());
    Ok(())
}
```

## `st_gid`

```rust
fn st_gid(&self) -> u32
```

Required. Stable since 1.8.0.

Returns the group ID of the file owner.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_gid());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/fs.rs#L98).
