# `std::fs::Dir`: `remove_dir`

```rust
pub fn remove_dir<P: AsRef<Path>>(&self, path: P) -> Result<()>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to remove a directory relative to this directory.

This function interprets `path` relative to the directory provided by `self`. To remove a directory
relative to the current working directory, or at an absolute path, see
[`fs::remove_dir`](../remove-dir-function.md).

## Errors

This function will return an error if `path` does not point to an existing directory.
Other errors may also be returned according to [`OpenOptions::open`](../open-options-struct/open.md).

## Examples

```rust,no_run
#![feature(dirfd)]
use std::{fs::Dir};

fn main() -> std::io::Result<()> {
    let dir = Dir::open("foo")?;
    dir.remove_dir("bar")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1869).
