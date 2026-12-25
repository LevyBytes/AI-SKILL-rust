# `std::os::unix::fs::symlink` function

```rust
pub fn symlink<P: AsRef<Path>, Q: AsRef<Path>>(original: P, link: Q) -> Result<()>
```

`std::os::unix::fs::symlink`. Stable since 1.1.0.

Creates a new symbolic link on the filesystem.

The `link` path will be a symbolic link pointing to the `original` path.

## Examples

```rust,ignore
use std::os::unix::fs;

fn main() -> std::io::Result<()> {
    fs::symlink("a.txt", "b.txt")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L1100).
