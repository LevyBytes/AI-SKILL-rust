# `FileType`: `is_dir`

```rust
#[must_use]
pub fn is_dir(&self) -> bool
```

`impl FileType`. Stable since 1.1.0.

Tests whether this file type represents a directory. The
result is mutually exclusive to the results of
[`is_file`](is-file.md) and [`is_symlink`](is-symlink.md); only zero or one of these
tests may pass.

## Examples

```rust,no_run
fn main() -> std::io::Result<()> {
    use std::fs;

    let metadata = fs::metadata("foo.txt")?;
    let file_type = metadata.file_type();

    assert_eq!(file_type.is_dir(), false);
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2638).
