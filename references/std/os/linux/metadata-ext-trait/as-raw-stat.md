# `std::os::linux::fs::MetadataExt`: `as_raw_stat`

```rust
fn as_raw_stat(&self) -> &stat
```

Required. Stable since 1.1.0. Deprecated since 1.8.0: other methods of this trait are now preferred.

Gain a reference to the underlying `stat` structure which contains
the raw information returned by the OS.

The contents of the returned [`stat`](../stat-struct.md) are **not** consistent across
Unix platforms. The `os::unix::fs::MetadataExt` trait contains the
cross-Unix abstractions contained within the raw stat.

## Examples

```rust,ignore
use std::fs;
use std::io;
use std::os::linux::fs::MetadataExt;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let stat = meta.as_raw_stat();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/fs.rs#L43).
