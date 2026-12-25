# `Metadata`: `is_symlink`

```rust
#[must_use]
pub fn is_symlink(&self) -> bool
```

`impl Metadata`. Stable since 1.58.0.

Returns `true` if this metadata is for a symbolic link.

## Examples

```rust,ignore
use std::fs;
use std::path::Path;
use std::os::unix::fs::symlink;

fn main() -> std::io::Result<()> {
    let link_path = Path::new("link");
    symlink("/origin_does_not_exist/", link_path)?;

    let metadata = fs::symlink_metadata(link_path)?;

    assert!(metadata.is_symlink());
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2277).
