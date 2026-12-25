# `std::os::unix::fs::DirEntryExt`: `ino`

```rust
pub trait DirEntryExt
```

`std::os::unix::fs::DirEntryExt`. Stable since 1.1.0.

Unix-specific extension methods for [`fs::DirEntry`](../../../fs/dir-entry-struct/dir-entry-struct.md).

## `ino`

```rust
fn ino(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the underlying `d_ino` field in the contained `dirent`
structure.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::DirEntryExt;

if let Ok(entries) = fs::read_dir(".") {
    for entry in entries {
        if let Ok(entry) = entry {
            // Here, `entry` is a `DirEntry`.
            println!("{:?}: {}", entry.file_name(), entry.ino());
        }
    }
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L1018).
