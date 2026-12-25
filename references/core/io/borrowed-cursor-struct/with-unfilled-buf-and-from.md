# `BorrowedCursor`: back to a `BorrowedBuf` with `with_unfilled_buf` and `From`

## `with_unfilled_buf`

```rust
pub fn with_unfilled_buf<R>(&mut self, f: impl FnOnce(&mut BorrowedBuf<'_, T>) -> R) -> R
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `core_io_borrowed_buf`.

Runs the given closure with a `BorrowedBuf` containing the unfilled part
of the cursor.

This enables inspecting what was written to the cursor.

### Panics

Panics if the `BorrowedBuf` given to the closure is replaced by another
one.

## `From<BorrowedCursor<'data, T>>` for `BorrowedBuf<'data, T>`

```rust
impl<'data, T: Copy> From<BorrowedCursor<'data, T>> for BorrowedBuf<'data, T>
```

Nightly-only: `core_io_borrowed_buf`.

Creates a new `BorrowedBuf` from a cursor.

Use `BorrowedCursor::with_unfilled_buf` instead for a safer alternative.

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L430).
