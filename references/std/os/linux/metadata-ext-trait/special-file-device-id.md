# `std::os::linux::fs::MetadataExt`: `st_rdev`

```rust
fn st_rdev(&self) -> u64
```

Required. Stable since 1.8.0.

Returns the device ID that this file represents. Only relevant for special file.

## Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    println!("{}", meta.st_rdev());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/fs.rs#L170).
