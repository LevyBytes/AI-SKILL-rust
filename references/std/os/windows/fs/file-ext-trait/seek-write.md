# `std::os::windows::fs::FileExt`: `seek_write`

```rust
fn seek_write(&self, buf: &[u8], offset: u64) -> Result<usize>
```

Required. Stable since 1.15.0.

Seeks to a given position and writes a number of bytes.

Returns the number of bytes written.

The offset is relative to the start of the file and thus independent
from the current cursor. The current cursor **is** affected by this
function, it is set to the end of the write.

When writing beyond the end of the file, the file is appropriately
extended and the intermediate bytes are set to zero.

Note that similar to `File::write`, it is not an error to return a
short write. When returning from such a short write, the file pointer
is still updated.

## Examples

```rust,no_run
use std::fs::File;
use std::os::windows::prelude::*;

fn main() -> std::io::Result<()> {
    let mut buffer = File::create("foo.txt")?;

    // Write a byte string starting 72 bytes from
    // the start of the file.
    buffer.seek_write(b"some bytes", 72)?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L187).
