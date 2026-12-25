# `std::os::windows::fs::MetadataExt`: `file_attributes`

```rust
fn file_attributes(&self) -> u32
```

Required. Stable since 1.1.0.

Returns the value of the `dwFileAttributes` field of this metadata.

This field contains the file system attribute information for a file
or directory. For possible values and their descriptions, see
[File Attribute Constants](https://docs.microsoft.com/windows/win32/fileio/file-attribute-constants) in the Windows Dev Center.

## Examples

```rust,no_run
use std::io;
use std::fs;
use std::os::windows::prelude::*;

fn main() -> io::Result<()> {
    let metadata = fs::metadata("foo.txt")?;
    let attributes = metadata.file_attributes();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L587).
