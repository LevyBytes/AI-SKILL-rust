# `DirEntry`: `file_type`

```rust
pub fn file_type(&self) -> Result<FileType>
```

`impl DirEntry`. Stable since 1.1.0.

Returns the file type for the file that this entry points at.

This function will not traverse symlinks if this entry points at a
symlink.

## Platform-specific behavior

On Windows and most Unix platforms this function is free (no extra
system calls needed), but some Unix platforms may require the equivalent
call to `symlink_metadata` to learn about the target file type.

## Examples

```rust
use std::fs;

if let Ok(entries) = fs::read_dir(".") {
    for entry in entries {
        if let Ok(entry) = entry {
            // Here, `entry` is a `DirEntry`.
            if let Ok(file_type) = entry.file_type() {
                // Now let's show our entry's file type!
                println!("{:?}: {:?}", entry.path(), file_type);
            } else {
                println!("Couldn't get file type for {:?}", entry.path());
            }
        }
    }
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2856).
