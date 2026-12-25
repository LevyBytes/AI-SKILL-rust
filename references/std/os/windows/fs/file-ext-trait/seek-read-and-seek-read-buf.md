# `std::os::windows::fs::FileExt`: `seek_read` and `seek_read_buf`

## `seek_read`

```rust
fn seek_read(&self, buf: &mut [u8], offset: u64) -> Result<usize>
```

Required. Stable since 1.15.0.

Seeks to a given position and reads a number of bytes.

Returns the number of bytes read.

The offset is relative to the start of the file and thus independent
from the current cursor. The current cursor **is** affected by this
function, it is set to the end of the read.

Reading beyond the end of the file will always return with a length of
0\.

Note that similar to `File::read`, it is not an error to return with a
short read. When returning from such a short read, the file pointer is
still updated.

### Examples

```rust,no_run
use std::io;
use std::fs::File;
use std::os::windows::prelude::*;

fn main() -> io::Result<()> {
    let mut file = File::open("foo.txt")?;
    let mut buffer = [0; 10];

    // Read 10 bytes, starting 72 bytes from the
    // start of the file.
    file.seek_read(&mut buffer[..], 72)?;
    Ok(())
}
```

## `seek_read_buf`

```rust
fn seek_read_buf(&self, buf: BorrowedCursor<'_, u8>, offset: u64) -> Result<()>
```

Provided. Nightly-only: `read_buf_at`.

Seeks to a given position and reads some bytes into the buffer.

This is equivalent to the [`seek_read`](#seek_read) method, except that it is passed
a [`BorrowedCursor`](../../../../../core/io/borrowed-cursor-struct/borrowed-cursor-struct.md) rather than `&mut [u8]` to allow use with uninitialized buffers. The
new data will be appended to any existing contents of `buf`.

Reading beyond the end of the file will always succeed without reading any bytes.

### Examples

```rust,no_run
#![feature(core_io_borrowed_buf)]
#![feature(read_buf_at)]

use std::io;
use std::io::BorrowedBuf;
use std::fs::File;
use std::mem::MaybeUninit;
use std::os::windows::prelude::*;

fn main() -> io::Result<()> {
    let mut file = File::open("pi.txt")?;

    // Read some bytes starting from offset 2
    let mut buf: [MaybeUninit<u8>; 10] = [MaybeUninit::uninit(); 10];
    let mut buf = BorrowedBuf::from(buf.as_mut_slice());
    file.seek_read_buf(buf.unfilled(), 2)?;

    assert!(buf.filled().starts_with(b"1"));

    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L51).
