# `std::os::unix::fs::MetadataExt`: `dev`, `ino` and `nlink`

## `dev`

```rust
fn dev(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the ID of the device containing the file.

### Examples

```rust,ignore
use std::io;
use std::fs;
use std::os::unix::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let dev_id = meta.dev();
    Ok(())
}
```

## `ino`

```rust
fn ino(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the inode number.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let inode = meta.ino();
    Ok(())
}
```

## `nlink`

```rust
fn nlink(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the number of hard links pointing to this file.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let nb_hard_links = meta.nlink();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L572).
