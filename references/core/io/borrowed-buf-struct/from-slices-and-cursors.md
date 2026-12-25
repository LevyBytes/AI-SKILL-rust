# `BorrowedBuf`: `From` a slice, an uninitialized slice or a `BorrowedCursor`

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

## `From<BorrowedCursor<'data, T>>` for `BorrowedBuf<'data, T>`

```rust
impl<'data, T: Copy> From<BorrowedCursor<'data, T>> for BorrowedBuf<'data, T>
```

Nightly-only: `core_io_borrowed_buf`.

Creates a new `BorrowedBuf` from a cursor.

Use `BorrowedCursor::with_unfilled_buf` instead for a safer alternative.

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L61).
