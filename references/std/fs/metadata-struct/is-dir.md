# `Metadata`: `is_dir`

```rust
#[must_use]
pub fn is_dir(&self) -> bool
```

`impl Metadata`. Stable since 1.0.0.

Returns `true` if this metadata is for a directory. The
result is mutually exclusive to the result of
[`Metadata::is_file`](is-file.md), and will be false for symlink metadata
obtained from [`symlink_metadata`](../metadata-and-symlink-metadata.md#symlink_metadata).

## Examples

```rust,no_run
fn main() -> std::io::Result<()> {
    use std::fs;

    let metadata = fs::metadata("foo.txt")?;

    assert!(!metadata.is_dir());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2222).
