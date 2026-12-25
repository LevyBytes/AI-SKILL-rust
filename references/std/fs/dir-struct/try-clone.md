# `std::fs::Dir`: `try_clone`

```rust
pub fn try_clone(&self) -> Result<Self>
```

`impl Dir`. Nightly-only: `dirfd`.

Creates a new `Dir` instance that shares the same underlying directory handle
as the existing `Dir` instance.

## Examples

Creates two handles for a directory named `foo`:

```rust,no_run
#![feature(dirfd)]
use std::fs::Dir;

fn main() -> std::io::Result<()> {
    let dir = Dir::open("foo")?;
    let dir_copy = dir.try_clone()?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1891).
