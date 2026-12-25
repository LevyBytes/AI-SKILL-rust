# `std::os::unix::fs::FileExt`: `read_at`, `read_vectored_at` and `read_buf_at`

## `read_at`

```rust
fn read_at(&self, buf: &mut [u8], offset: u64) -> Result<usize>
```

Required. Stable since 1.15.0.

Reads a number of bytes starting from a given offset.

Returns the number of bytes read.

The offset is relative to the start of the file and thus independent
from the current cursor.

The current file cursor is not affected by this function.

Note that similar to [`File::read`](../../../../fs/file-struct/file-struct.md), it is not an error to return with a
short read.

### Examples

```rust,ignore
use std::io;
use std::fs::File;
use std::os::unix::prelude::FileExt;

fn main() -> io::Result<()> {
    let mut buf = [0u8; 8];
    let file = File::open("foo.txt")?;

    // We now read 8 bytes from the offset 10.
    let num_bytes_read = file.read_at(&mut buf, 10)?;
    println!("read {num_bytes_read} bytes: {buf:?}");
    Ok(())
}
```

## `read_vectored_at`

```rust
fn read_vectored_at(&self, bufs: &mut [IoSliceMut<'_>], offset: u64) -> Result<usize>
```

Provided. Nightly-only: `unix_file_vectored_at`.

Like `read_at`, except that it reads into a slice of buffers.

Data is copied to fill each buffer in order, with the final buffer
written to possibly being only partially filled. This method must behave
equivalently to a single call to read with concatenated buffers.

## `read_buf_at`

```rust
fn read_buf_at(&self, buf: BorrowedCursor<'_, u8>, offset: u64) -> Result<()>
```

Provided. Nightly-only: `read_buf_at`.

Reads some bytes starting from a given offset into the buffer.

This equivalent to the [`read_at`](#read_at) method, except that it is passed a
[`BorrowedCursor`](../../../../../core/io/borrowed-cursor-struct/borrowed-cursor-struct.md) rather than `&mut [u8]` to allow use with uninitialized buffers. The new
data will be appended to any existing contents of `buf`.

### Examples

```rust,ignore
#![feature(core_io_borrowed_buf)]
#![feature(read_buf_at)]

use std::io;
use std::io::BorrowedBuf;
use std::fs::File;
use std::mem::MaybeUninit;
use std::os::unix::prelude::*;

fn main() -> io::Result<()> {
    let mut file = File::open("pi.txt")?;

    // Read some bytes starting from offset 2
    let mut buf: [MaybeUninit<u8>; 10] = [MaybeUninit::uninit(); 10];
    let mut buf = BorrowedBuf::from(buf.as_mut_slice());
    file.read_buf_at(buf.unfilled(), 2)?;

    assert!(buf.filled().starts_with(b"1"));

    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L61).
