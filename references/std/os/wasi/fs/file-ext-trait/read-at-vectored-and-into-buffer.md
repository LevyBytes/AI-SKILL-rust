# `std::os::wasi::fs::FileExt`: `read_at`, `read_vectored_at` and `read_buf_at`

## `read_at`

```rust
fn read_at(&self, buf: &mut [u8], offset: u64) -> Result<usize>
```

Required. Nightly-only: `wasi_ext`.

Reads a number of bytes starting from a given offset.

Returns the number of bytes read.

The offset is relative to the start of the file and thus independent
from the current cursor.

The current file cursor is not affected by this function.

Note that similar to [`File::read`](../../../../fs/file-struct/file-struct.md), it is not an error to return with a
short read.

## `read_vectored_at`

```rust
fn read_vectored_at(&self, bufs: &mut [IoSliceMut<'_>], offset: u64) -> Result<usize>
```

Required. Nightly-only: `wasi_ext`.

Reads a number of bytes starting from a given offset.

Returns the number of bytes read.

The offset is relative to the start of the file and thus independent
from the current cursor.

The current file cursor is not affected by this function.

Note that similar to [`File::read_vectored`](../../../../../alloc/io/read-trait/read-vectored-and-is-read-vectored.md), it is not an error to
return with a short read.

## `read_buf_at`

```rust
fn read_buf_at(&self, buf: BorrowedCursor<'_, u8>, offset: u64) -> Result<()>
```

Required. Nightly-only: `wasi_ext`.

Reads some bytes starting from a given offset into the buffer.

This equivalent to the [`read_at`](#read_at) method, except that it is passed a
[`BorrowedCursor`](../../../../../core/io/borrowed-cursor-struct/borrowed-cursor-struct.md) rather than `&mut [u8]` to allow use with uninitialized buffers. The new
data will be appended to any existing contents of `buf`.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/wasi/fs.rs#L35).
