# `std::os::unix::fs::FileTypeExt`: `is_block_device` and `is_char_device`

## `is_block_device`

```rust
fn is_block_device(&self) -> bool
```

Required. Stable since 1.5.0.

Returns `true` if this file type is a block device.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::FileTypeExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("block_device_file")?;
    let file_type = meta.file_type();
    assert!(file_type.is_block_device());
    Ok(())
}
```

## `is_char_device`

```rust
fn is_char_device(&self) -> bool
```

Required. Stable since 1.5.0.

Returns `true` if this file type is a char device.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::FileTypeExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("char_device_file")?;
    let file_type = meta.file_type();
    assert!(file_type.is_char_device());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L940).
