# `Metadata`: `is_file`

```rust
#[must_use]
pub fn is_file(&self) -> bool
```

`impl Metadata`. Stable since 1.0.0.

Returns `true` if this metadata is for a regular file. The
result is mutually exclusive to the result of
[`Metadata::is_dir`](is-dir.md), and will be false for symlink metadata
obtained from [`symlink_metadata`](../metadata-and-symlink-metadata.md#symlink_metadata).

When the goal is simply to read from (or write to) the source, the most
reliable way to test the source can be read (or written to) is to open
it. Only using `is_file` can break workflows like `diff <( prog_a )` on
a Unix-like system for example. See [`File::open`](../file-struct/open-and-open-buffered.md#open) or
[`OpenOptions::open`](../open-options-struct/open.md) for more information.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    let metadata = fs::metadata("foo.txt")?;

    assert!(metadata.is_file());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2251).
