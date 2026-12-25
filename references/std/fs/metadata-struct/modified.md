# `Metadata`: `modified`

```rust
pub fn modified(&self) -> Result<SystemTime>
```

`impl Metadata`. Stable since 1.10.0.

Returns the last modification time listed in this metadata.

The returned value corresponds to the `mtime` field of `stat` on Unix
platforms and the `ftLastWriteTime` field on Windows platforms.

## Errors

This field might not be available on all platforms, and will return an
`Err` on platforms where it is not available.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    let metadata = fs::metadata("foo.txt")?;

    if let Ok(time) = metadata.modified() {
        println!("{time:?}");
    } else {
        println!("Not supported on this platform");
    }
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2349).
