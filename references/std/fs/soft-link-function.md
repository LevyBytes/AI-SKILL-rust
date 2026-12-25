# `std::fs::soft_link` function

```rust
pub fn soft_link<P: AsRef<Path>, Q: AsRef<Path>>(original: P, link: Q) -> Result<()>
```

`std::fs::soft_link`. Stable since 1.0.0. Deprecated since 1.1.0: replaced with std::os::unix::fs::symlink and std::os::windows::fs::{symlink_file, symlink_dir}.

Creates a new symbolic link on the filesystem.

The `link` path will be a symbolic link pointing to the `original` path.
On Windows, this will be a file symlink, not a directory symlink;
for this reason, the platform-specific [`std::os::unix::fs::symlink`](../os/unix/fs/symlink-function.md)
and [`std::os::windows::fs::symlink_file`](../os/windows/fs/symlinks-and-junction-point.md#symlink_file) or [`symlink_dir`](../os/windows/fs/symlinks-and-junction-point.md#symlink_dir) should be
used instead to make the intent explicit.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    fs::soft_link("a.txt", "b.txt")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L3220).
