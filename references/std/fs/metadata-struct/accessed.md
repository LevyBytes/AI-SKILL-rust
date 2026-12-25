# `Metadata`: `accessed`

```rust
pub fn accessed(&self) -> Result<SystemTime>
```

`impl Metadata`. Stable since 1.10.0.

Returns the last access time of this metadata.

The returned value corresponds to the `atime` field of `stat` on Unix
platforms and the `ftLastAccessTime` field on Windows platforms.

Note that not all platforms will keep this field update in a file's
metadata, for example Windows has an option to disable updating this
time when files are accessed and Linux similarly has `noatime`.

## Errors

This field might not be available on all platforms, and will return an
`Err` on platforms where it is not available.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    let metadata = fs::metadata("foo.txt")?;

    if let Ok(time) = metadata.accessed() {
        println!("{time:?}");
    } else {
        println!("Not supported on this platform");
    }
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2385).
