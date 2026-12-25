# `std::fs::Dir`: `open_for_traversal`

```rust
pub fn open_for_traversal<P: AsRef<Path>>(path: P) -> Result<Self>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to open a directory at `path` with the minimum permissions for traversal.

The permissions requested by this function are guaranteed to be sufficient to open a child
file or folder, but not necessarily to list all children.

## Errors

This function may return an error according to [`OpenOptions::open`](../open-options-struct/open.md).

## Examples

```rust,no_run
#![feature(dirfd)]
use std::{fs::Dir, io};

fn main() -> std::io::Result<()> {
    let foo = Dir::open_for_traversal("foo")?;
    let foobar = foo.open_dir("bar")?;
    let mut foobarbaz = foobar.open_file("baz")?;
    let contents = io::read_to_string(foobarbaz)?;
    assert_eq!(contents, "Hello, world!");
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1634).
