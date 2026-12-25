# `Metadata`: `permissions`

```rust
#[must_use]
pub fn permissions(&self) -> Permissions
```

`impl Metadata`. Stable since 1.0.0.

Returns the permissions of the file this metadata is for.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    let metadata = fs::metadata("foo.txt")?;

    assert!(!metadata.permissions().readonly());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2317).
