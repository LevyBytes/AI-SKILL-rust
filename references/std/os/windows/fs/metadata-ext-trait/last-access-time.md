# `std::os::windows::fs::MetadataExt`: `last_access_time`

```rust
fn last_access_time(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the value of the `ftLastAccessTime` field of this metadata.

[The value counts 100-nanosecond intervals since 1601, as in `FILETIME`](creation-time.md).

For a file, the value specifies the last time that a file was read
from or written to. For a directory, the value specifies when
the directory was created. For both files and directories, the
specified date is correct, but the time of day is always set to
midnight.

If the underlying filesystem does not support last access time, the
returned value is 0.

## Examples

```rust,no_run
use std::io;
use std::fs;
use std::os::windows::prelude::*;

fn main() -> io::Result<()> {
    let metadata = fs::metadata("foo.txt")?;
    let last_access_time = metadata.last_access_time();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L653).
