# `slice`: `Write` for `&mut [u8]` and `From` for `BorrowedBuf`

## `Write` for `&mut [u8]`

```rust
impl Write for &mut [u8]
```

Stable since 1.0.0.

Write is implemented for `&mut [u8]` by copying into the slice, overwriting
its data.

Note that writing updates the slice to point to the yet unwritten part.
The slice will be empty when it has been completely overwritten.

If the number of bytes to be written exceeds the size of the slice, write operations will
return short writes: ultimately, `Ok(0)`; in this situation, `write_all` returns an error of
kind `ErrorKind::WriteZero`.

## `From<&'data mut [T]>` for `BorrowedBuf<'data, T>`

```rust
impl<'data, T: Copy> From<&'data mut [T]> for BorrowedBuf<'data, T>
```

Nightly-only: `core_io_borrowed_buf`.

Creates a new `BorrowedBuf` from a fully initialized slice.

## `From<&'data mut [MaybeUninit<T>]>` for `BorrowedBuf<'data, T>`

```rust
impl<'data, T: Copy> From<&'data mut [MaybeUninit<T>]> for BorrowedBuf<'data, T>
```

Nightly-only: `core_io_borrowed_buf`.

Creates a new `BorrowedBuf` from an uninitialized buffer.

Source: [`impls.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/impls.rs#L113), [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs).
