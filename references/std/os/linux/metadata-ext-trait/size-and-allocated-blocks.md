# `std::os::linux::fs::MetadataExt`: `st_size`, `st_blksize` and `st_blocks`

## `st_size`

```rust
fn st_size(&self) -> u64
```

Required. Stable since 1.8.0.

Returns the size of the file (if it is a regular file or a symbolic link) in bytes.

The size of a symbolic link is the length of the pathname it contains,
without a terminating null byte.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_size());
    Ok(())
}
```

## `st_blksize`

```rust
fn st_blksize(&self) -> u64
```

Required. Stable since 1.8.0.

Returns the "preferred" block size for efficient filesystem I/O.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_blksize());
    Ok(())
}
```

## `st_blocks`

```rust
fn st_blocks(&self) -> u64
```

Required. Stable since 1.8.0.

Returns the number of blocks allocated to the file, 512-byte units.

### Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_blocks());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/fs.rs#L191).
