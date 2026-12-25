# `std::io::BorrowedCursor` struct

`std::io::BorrowedCursor`, also `core::io::BorrowedCursor`.

```rust
pub struct BorrowedCursor<'a, T> { /* private fields */ }
```

Nightly-only: `core_io_borrowed_buf`.

A writeable view of the unfilled portion of a [`BorrowedBuf`](../borrowed-buf-struct/borrowed-buf-struct.md).

The unfilled portion may be uninitialized; see [`BorrowedBuf`](../borrowed-buf-struct/borrowed-buf-struct.md) for details.

Data can be written directly to the cursor by using [`append`](append.md) or
indirectly by getting a slice of part or all of the cursor and writing into the slice. In the
indirect case, the caller must call [`advance`](as-mut-advance-and-advance-checked.md#advance) after writing to inform
the cursor how many elements have been written.

Once elements are written to the cursor, they become part of the filled portion of the
underlying `BorrowedBuf` and can no longer be accessed or re-written by the cursor. In other
words, the cursor tracks the unfilled part of the underlying `BorrowedBuf`.

The lifetime `'a` is a bound on the lifetime of the underlying buffer (which means it is a bound
on the elements in that buffer by transitivity).

## Trait implementations

```rust
impl<'data, T: Copy> From<BorrowedCursor<'data, T>> for BorrowedBuf<'data, T>
impl<T: Send> Send for BorrowedCursor<'_, T>
impl<T: Sync> Sync for BorrowedCursor<'_, T>
impl<T> Debug for BorrowedCursor<'_, T>
impl<'a> Write for BorrowedCursor<'a, u8>
```

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L206).
