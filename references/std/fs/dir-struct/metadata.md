# `std::fs::Dir`: `metadata`

```rust
pub fn metadata(&self) -> Result<Metadata>
```

`impl Dir`. Nightly-only: `dirfd`.

Queries metadata about the underlying directory.

## Examples

```rust,no_run
#![feature(dirfd)]
use std::fs::Dir;

fn main() -> std::io::Result<()> {
    let dir = Dir::open("foo")?;
    let metadata = dir.metadata()?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1653).
