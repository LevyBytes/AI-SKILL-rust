# `Metadata`: `file_type`

```rust
#[must_use]
pub fn file_type(&self) -> FileType
```

`impl Metadata`. Stable since 1.1.0.

Returns the file type for this metadata.

## Examples

```rust,no_run
fn main() -> std::io::Result<()> {
    use std::fs;

    let metadata = fs::metadata("foo.txt")?;

    println!("{:?}", metadata.file_type());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2199).
