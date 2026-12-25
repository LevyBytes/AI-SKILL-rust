# `File`: `metadata`

```rust
pub fn metadata(&self) -> Result<Metadata>
```

`impl File`. Stable since 1.0.0.

Queries metadata about the underlying file.

## Examples

```rust,no_run
use std::fs::File;

fn main() -> std::io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let metadata = f.metadata()?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1142).
