# `std::os::windows::fs::FileExt`: `seek_write_all`

```rust
fn seek_write_all(&self, buf: &[u8], offset: u64) -> Result<()>
```

Provided. Nightly-only: `seek_read_exact_seek_write_all`.

Seeks to a given position and attempts to write an entire buffer.

The offset is relative to the start of the file and thus independent
from the current cursor. The current cursor **is** affected by this
function, it is set to the end of the write.

This method will continuously call [`seek_write`](seek-write.md) until there is no more data
to be written or an error of non-[`io::ErrorKind::Interrupted`](../../../../../core/io/error-kind-enum/error-kind-enum.md) kind is
returned. This method will not return until the entire buffer has been
successfully written or such an error occurs. The first error that is
not of [`io::ErrorKind::Interrupted`](../../../../../core/io/error-kind-enum/error-kind-enum.md) kind generated from this method will be
returned.

## Errors

This function will return the first error of
non-[`io::ErrorKind::Interrupted`](../../../../../core/io/error-kind-enum/error-kind-enum.md) kind that [`seek_write`](seek-write.md) returns.

## Examples

```rust,no_run
#![feature(seek_read_exact_seek_write_all)]

use std::fs::File;
use std::os::windows::prelude::*;

fn main() -> std::io::Result<()> {
    let mut buffer = File::create("foo.txt")?;

    // Write a byte string starting 72 bytes from
    // the start of the file.
    buffer.seek_write_all(b"some bytes", 72)?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L228).
