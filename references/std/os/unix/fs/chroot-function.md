# `std::os::unix::fs::chroot` function

```rust
pub fn chroot<P: AsRef<Path>>(dir: P) -> Result<()>
```

`std::os::unix::fs::chroot`. Stable since 1.56.0.

Change the root directory of the current process to the specified path.

This typically requires privileges, such as root or a specific capability.

This does not change the current working directory; you should call
[`std::env::set_current_dir`](../../../env/current-dir-and-set-current-dir.md#set_current_dir) afterwards.

## Examples

```rust,ignore
use std::os::unix::fs;

fn main() -> std::io::Result<()> {
    fs::chroot("/sandbox")?;
    std::env::set_current_dir("/")?;
    // continue working in sandbox
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L1228).
