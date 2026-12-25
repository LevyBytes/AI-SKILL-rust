# `BorrowedCursor`: `capacity` and `written`

## `capacity`

```rust
pub fn capacity(&self) -> usize
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns the available space in the cursor.

## `written`

```rust
pub fn written(&self) -> usize
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns the number of elements written to the `BorrowedBuf` this cursor was created from.

In particular, the count returned is shared by all reborrows of the cursor.

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L322).
