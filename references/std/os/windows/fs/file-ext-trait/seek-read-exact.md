# `std::os::windows::fs::FileExt`: `seek_read_exact`

```rust
fn seek_read_exact(&self, buf: &mut [u8], offset: u64) -> Result<()>
```

Provided. Nightly-only: `seek_read_exact_seek_write_all`.

Seeks to a given position and reads the exact number of bytes required to fill `buf`.

The offset is relative to the start of the file and thus independent
from the current cursor. The current cursor **is** affected by this
function, it is set to the end of the read.

Similar to [`io::Read::read_exact`](../../../../../alloc/io/read-trait/read-exact.md) but uses [`seek_read`](seek-read-and-seek-read-buf.md#seek_read) instead of `read`.

## Errors

If this function encounters an error of the kind
[`io::ErrorKind::Interrupted`](../../../../../core/io/error-kind-enum/error-kind-enum.md) then the error is ignored and the operation
will continue.

[End of file before the buffer is full: `UnexpectedEof`](../../../wasi/fs/file-ext-trait/read-exact-at.md#errors).

If any other read error is encountered then this function immediately
returns. The contents of `buf` are unspecified in this case.

[How many bytes were read when the function returns an error](../../../../../alloc/io/read-trait/read-exact.md#errors).

## Examples

```rust,no_run
#![feature(seek_read_exact_seek_write_all)]

use std::io;
use std::fs::File;
use std::os::windows::prelude::*;

fn main() -> io::Result<()> {
    let mut file = File::open("foo.txt")?;
    let mut buffer = [0; 10];

    // Read 10 bytes, starting 72 bytes from the
    // start of the file.
    file.seek_read_exact(&mut buffer[..], 72)?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L101).
