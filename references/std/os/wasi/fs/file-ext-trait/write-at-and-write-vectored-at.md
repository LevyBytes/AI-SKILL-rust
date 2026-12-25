# `std::os::wasi::fs::FileExt`: `write_at` and `write_vectored_at`

## `write_at`

```rust
fn write_at(&self, buf: &[u8], offset: u64) -> Result<usize>
```

Required. Nightly-only: `wasi_ext`.

Writes a number of bytes starting from a given offset.

Returns the number of bytes written.

The offset is relative to the start of the file and thus independent
from the current cursor.

The current file cursor is not affected by this function.

When writing beyond the end of the file, the file is appropriately
extended and the intermediate bytes are initialized with the value 0.

Note that similar to [`File::write`](../../../../fs/file-struct/file-struct.md), it is not an error to return a
short write.

## `write_vectored_at`

```rust
fn write_vectored_at(&self, bufs: &[IoSlice<'_>], offset: u64) -> Result<usize>
```

Required. Nightly-only: `wasi_ext`.

Writes a number of bytes starting from a given offset.

Returns the number of bytes written.

The offset is relative to the start of the file and thus independent
from the current cursor.

The current file cursor is not affected by this function.

When writing beyond the end of the file, the file is appropriately
extended and the intermediate bytes are initialized with the value 0.

Note that similar to [`File::write_vectored`](../../../../../core/io/write-trait/write-vectored-and-is-write-vectored.md), it is not an error to return a
short write.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/wasi/fs.rs#L114).
