# `std::os::unix::fs::FileExt`: `read_exact_at` and `read_buf_exact_at`

## `read_exact_at`

```rust
fn read_exact_at(&self, buf: &mut [u8], offset: u64) -> Result<()>
```

Provided. Stable since 1.33.0.

Reads the exact number of bytes required to fill `buf` from the given offset.

The offset is relative to the start of the file and thus independent
from the current cursor.

The current file cursor is not affected by this function.

Similar to [`io::Read::read_exact`](../../../../../alloc/io/read-trait/read-exact.md) but uses [`read_at`](read-at-vectored-and-into-buffer.md#read_at) instead of `read`.

### Errors

If this function encounters an error of the kind
[`io::ErrorKind::Interrupted`](../../../../../core/io/error-kind-enum/error-kind-enum.md) then the error is ignored and the operation
will continue.

[End of file before the buffer is full: `UnexpectedEof`](../../../wasi/fs/file-ext-trait/read-exact-at.md#errors).

If any other read error is encountered then this function immediately
returns. The contents of `buf` are unspecified in this case.

[How many bytes were read when the function returns an error](../../../../../alloc/io/read-trait/read-exact.md#errors).

### Examples

```rust,ignore
use std::io;
use std::fs::File;
use std::os::unix::prelude::FileExt;

fn main() -> io::Result<()> {
    let mut buf = [0u8; 8];
    let file = File::open("foo.txt")?;

    // We now read exactly 8 bytes from the offset 10.
    file.read_exact_at(&mut buf, 10)?;
    println!("read {} bytes: {:?}", buf.len(), buf);
    Ok(())
}
```

## `read_buf_exact_at`

```rust
fn read_buf_exact_at(&self, buf: BorrowedCursor<'_, u8>, offset: u64) -> Result<()>
```

Provided. Nightly-only: `read_buf_at`.

Reads the exact number of bytes required to fill the buffer from a given offset.

This is equivalent to the [`read_exact_at`](#read_exact_at) method, except that it
is passed a [`BorrowedCursor`](../../../../../core/io/borrowed-cursor-struct/borrowed-cursor-struct.md) rather than `&mut [u8]` to allow use with uninitialized
buffers. The new data will be appended to any existing contents of `buf`.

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

    // Read exactly 10 bytes starting from offset 2
    let mut buf: [MaybeUninit<u8>; 10] = [MaybeUninit::uninit(); 10];
    let mut buf = BorrowedBuf::from(buf.as_mut_slice());
    file.read_buf_exact_at(buf.unfilled(), 2)?;

    assert_eq!(buf.filled(), b"1415926535");

    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L120).
