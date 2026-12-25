# `std::os::unix::fs::FileTypeExt`: `is_fifo`

```rust
fn is_fifo(&self) -> bool
```

Required. Stable since 1.5.0.

Returns `true` if this file type is a fifo.

## Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::FileTypeExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("fifo_file")?;
    let file_type = meta.file_type();
    assert!(file_type.is_fifo());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L978).
