# `FileType`: `is_symlink`

```rust
#[must_use]
pub fn is_symlink(&self) -> bool
```

`impl FileType`. Stable since 1.1.0.

Tests whether this file type represents a symbolic link.
The result is mutually exclusive to the results of
[`is_dir`](is-dir.md) and [`is_file`](is-file.md); only zero or one of these
tests may pass.

The underlying [`Metadata`](../metadata-struct/metadata-struct.md) struct needs to be retrieved
with the [`fs::symlink_metadata`](../metadata-and-symlink-metadata.md#symlink_metadata) function and not the
[`fs::metadata`](../metadata-and-symlink-metadata.md#metadata) function. The [`fs::metadata`](../metadata-and-symlink-metadata.md#metadata) function
follows symbolic links, so `is_symlink` would always
return `false` for the target file.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    let metadata = fs::symlink_metadata("foo.txt")?;
    let file_type = metadata.file_type();

    assert_eq!(file_type.is_symlink(), false);
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2707).
