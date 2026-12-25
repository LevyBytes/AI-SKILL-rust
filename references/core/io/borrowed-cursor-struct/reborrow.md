# `BorrowedCursor`: `reborrow`

```rust
pub fn reborrow<'this>(&'this mut self) -> BorrowedCursor<'this, T>
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `core_io_borrowed_buf`.

Reborrows this cursor by cloning it with a smaller lifetime.

Since a cursor maintains unique access to its underlying buffer, the borrowed cursor is
not accessible while the new cursor exists.

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L316).
