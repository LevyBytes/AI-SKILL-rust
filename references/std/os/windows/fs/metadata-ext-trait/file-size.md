# `std::os::windows::fs::MetadataExt`: `file_size`

```rust
fn file_size(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the value of the `nFileSize` fields of this
metadata.

The returned value does not have meaning for directories.

## Examples

```rust,no_run
use std::io;
use std::fs;
use std::os::windows::prelude::*;

fn main() -> io::Result<()> {
    let metadata = fs::metadata("foo.txt")?;
    let file_size = metadata.file_size();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L709).
