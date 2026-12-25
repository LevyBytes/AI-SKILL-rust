# `BorrowedCursor`: `append`

```rust
pub fn append(&mut self, buf: &[T])
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `core_io_borrowed_buf`.

Append elements to the cursor, advancing position within its buffer.

## Panics

Panics if `self.capacity()` is less than `buf.len()`.

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L409).
