# `std::os::windows::fs::MetadataExt`: `creation_time`

```rust
fn creation_time(&self) -> u64
```

Required. Stable since 1.1.0.

Returns the value of the `ftCreationTime` field of this metadata.

The returned 64-bit value is equivalent to a [`FILETIME`](https://docs.microsoft.com/windows/win32/api/minwinbase/ns-minwinbase-filetime) struct,
which represents the number of 100-nanosecond intervals since
January 1, 1601 (UTC). The struct is automatically
converted to a `u64` value, as that is the recommended way
to use it.

If the underlying filesystem does not support creation time, the
returned value is 0.

## Examples

```rust,no_run
use std::io;
use std::fs;
use std::os::windows::prelude::*;

fn main() -> io::Result<()> {
    let metadata = fs::metadata("foo.txt")?;
    let creation_time = metadata.creation_time();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L617).
