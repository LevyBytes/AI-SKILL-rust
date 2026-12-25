# `std::os::unix::fs::DirEntryExt2`: `file_name_ref`

```rust
pub trait DirEntryExt2
```

`std::os::unix::fs::DirEntryExt2`. Nightly-only: `dir_entry_ext2`.

Unix-specific extension methods for [`fs::DirEntry`](../../../fs/dir-entry-struct/dir-entry-struct.md).

## `file_name_ref`

```rust
fn file_name_ref(&self) -> &OsStr
```

Required. Nightly-only: `dir_entry_ext2`.

Returns a reference to the underlying `OsStr` of this entry's filename.

### Examples

```rust,ignore
#![feature(dir_entry_ext2)]
use std::os::unix::fs::DirEntryExt2;
use std::{fs, io};

fn main() -> io::Result<()> {
    let mut entries = fs::read_dir(".")?.collect::<Result<Vec<_>, io::Error>>()?;
    entries.sort_unstable_by(|a, b| a.file_name_ref().cmp(b.file_name_ref()));

    for p in entries {
        println!("{p:?}");
    }

    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L1051).
