# `DirEntry`: `metadata`

```rust
pub fn metadata(&self) -> Result<Metadata>
```

`impl DirEntry`. Stable since 1.1.0.

Returns the metadata for the file that this entry points at.

This function will not traverse symlinks if this entry points at a
symlink. To traverse symlinks use [`fs::metadata`](../metadata-and-symlink-metadata.md#metadata) or [`fs::File::metadata`](../file-struct/metadata.md).

## Platform-specific behavior

On Windows this function is cheap to call (no extra system calls
needed), but on Unix platforms this function is the equivalent of
calling `symlink_metadata` on the path.

## Examples

```rust
use std::fs;

if let Ok(entries) = fs::read_dir(".") {
    for entry in entries {
        if let Ok(entry) = entry {
            // Here, `entry` is a `DirEntry`.
            if let Ok(metadata) = entry.metadata() {
                // Now let's show our entry's permissions!
                println!("{:?}: {:?}", entry.path(), metadata.permissions());
            } else {
                println!("Couldn't get metadata for {:?}", entry.path());
            }
        }
    }
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2821).
