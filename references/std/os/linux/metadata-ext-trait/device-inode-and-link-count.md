# `std::os::linux::fs::MetadataExt`: `st_dev`, `st_ino` and `st_nlink`

## `st_dev`

```rust
fn st_dev(&self) -> u64
```

Required. Stable since 1.8.0.

Returns the device ID on which this file resides.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_dev());
    Ok(())
}
```

## `st_ino`

```rust
fn st_ino(&self) -> u64
```

Required. Stable since 1.8.0.

Returns the inode number.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_ino());
    Ok(())
}
```

## `st_nlink`

```rust
fn st_nlink(&self) -> u64
```

Required. Stable since 1.8.0.

Returns the number of hard links to file.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_nlink());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/fs.rs#L62).
