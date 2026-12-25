# `std::os::unix::fs::MetadataExt`: `size`, `blksize` and `blocks`

## `size`

```rust
fn size(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the total size of this file in bytes.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let file_size = meta.size();
    Ok(())
}
```

## `blksize`

```rust
fn blksize(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the block size for filesystem I/O.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let block_size = meta.blksize();
    Ok(())
}
```

## `blocks`

```rust
fn blocks(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the number of blocks allocated to the file, in 512-byte units.

Please note that this may be smaller than `st_size / 512` when the file has holes.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let blocks = meta.blocks();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L702).
