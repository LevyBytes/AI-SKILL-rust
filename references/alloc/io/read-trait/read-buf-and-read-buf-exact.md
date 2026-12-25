# `Read`: reading into uninitialized memory with `read_buf` and `read_buf_exact`

## `read_buf`

```rust
fn read_buf(&mut self, buf: BorrowedCursor<'_, u8>) -> Result<()>
```

Provided. Nightly-only: `read_buf`.

Pull some bytes from this source into the specified buffer.

This is equivalent to the [`read`](read.md) method, except that it is passed a [`BorrowedCursor`](../../../core/io/borrowed-cursor-struct/borrowed-cursor-struct.md) rather than `[u8]` to allow use
with uninitialized buffers. The new data will be appended to any existing contents of `buf`.

The default implementation delegates to `read`.

This method makes it possible to return both data and an error but it is advised against.

## `read_buf_exact`

```rust
fn read_buf_exact(&mut self, cursor: BorrowedCursor<'_, u8>) -> Result<()>
```

Provided. Nightly-only: `read_buf`.

Reads the exact number of bytes required to fill `cursor`.

This is similar to the [`read_exact`](read-exact.md) method, except
that it is passed a [`BorrowedCursor`](../../../core/io/borrowed-cursor-struct/borrowed-cursor-struct.md) rather than `[u8]` to allow use
with uninitialized buffers.

### Errors

If this function encounters an error of the kind [`ErrorKind::Interrupted`](../../../core/io/error-kind-enum/error-kind-enum.md)
then the error is ignored and the operation will continue.

If this function encounters an "end of file" before completely filling
the buffer, it returns an error of the kind [`ErrorKind::UnexpectedEof`](../../../core/io/error-kind-enum/error-kind-enum.md).

If any other read error is encountered then this function immediately
returns.

If this function returns an error, all bytes read will be appended to `cursor`.

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L409).
