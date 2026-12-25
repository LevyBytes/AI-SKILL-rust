# `std::os::unix::fs::MetadataExt`: `rdev`

```rust
fn rdev(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the device ID of this file (if it is a special one).

## Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let device_id = meta.rdev();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L684).
