# `std::fs::Dir`: `rename`

```rust
pub fn rename<P: AsRef<Path>, Q: AsRef<Path>>(
    &self,
    from: P,
    to_dir: &Self,
    to: Q,
) -> Result<()>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to rename a file or directory relative to this directory to a new name, replacing
the destination file if present.

This function interprets `from` relative to the directory provided by `self` and `to` relative to the directory
provided by `to_dir`. To rename a file relative to the current working directory, or at an absolute path, see [`fs::rename`](../rename-function.md).

## Errors

This function will return an error if `from` does not point to an existing file or directory.
Other errors may also be returned according to [`OpenOptions::open`](../open-options-struct/open.md).

## Examples

```rust,no_run
#![feature(dirfd)]
use std::fs::Dir;

fn main() -> std::io::Result<()> {
    let dir = Dir::open("foo")?;
    dir.rename("bar.txt", &dir, "quux.txt")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1771).
