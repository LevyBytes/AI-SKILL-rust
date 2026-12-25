# `Metadata`: `created`

```rust
pub fn created(&self) -> Result<SystemTime>
```

`impl Metadata`. Stable since 1.10.0.

Returns the creation time listed in this metadata.

The returned value corresponds to the `btime` field of `statx` on
Linux kernel starting from to 4.11, the `birthtime` field of `stat` on other
Unix platforms, and the `ftCreationTime` field on Windows platforms.

## Errors

This field might not be available on all platforms, and will return an
`Err` on platforms or filesystems where it is not available.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    let metadata = fs::metadata("foo.txt")?;

    if let Ok(time) = metadata.created() {
        println!("{time:?}");
    } else {
        println!("Not supported on this platform or filesystem");
    }
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2418).
