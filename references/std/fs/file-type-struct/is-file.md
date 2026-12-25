# `FileType`: `is_file`

```rust
#[must_use]
pub fn is_file(&self) -> bool
```

`impl FileType`. Stable since 1.1.0.

Tests whether this file type represents a regular file.
The result is mutually exclusive to the results of
[`is_dir`](is-dir.md) and [`is_symlink`](is-symlink.md); only zero or one of these
tests may pass.

When the goal is simply to read from (or write to) the source, the most
reliable way to test the source can be read (or written to) is to open
it. Only using `is_file` can break workflows like `diff <( prog_a )` on
a Unix-like system for example. See [`File::open`](../file-struct/open-and-open-buffered.md#open) or
[`OpenOptions::open`](../open-options-struct/open.md) for more information.

## Examples

```rust,no_run
fn main() -> std::io::Result<()> {
    use std::fs;

    let metadata = fs::metadata("foo.txt")?;
    let file_type = metadata.file_type();

    assert_eq!(file_type.is_file(), true);
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2671).
