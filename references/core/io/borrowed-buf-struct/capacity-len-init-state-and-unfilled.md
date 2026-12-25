# `BorrowedBuf`: `capacity`, `len`, `is_init`, `set_init` and `unfilled`

## `capacity`

```rust
pub fn capacity(&self) -> usize
```

`impl<'data, T> BorrowedBuf<'data, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns the total capacity of the buffer.

## `len`

```rust
pub fn len(&self) -> usize
```

`impl<'data, T> BorrowedBuf<'data, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns the length of the filled part of the buffer.

## `is_init`

```rust
pub fn is_init(&self) -> bool
```

`impl<'data, T> BorrowedBuf<'data, T>`. Nightly-only: `borrowed_buf_init`.

Returns `true` if the buffer is initialized.

## `set_init`

```rust
pub unsafe fn set_init(&mut self) -> &mut Self
```

`impl<'data, T: Copy> BorrowedBuf<'data, T>`. Nightly-only: `borrowed_buf_init`.

Asserts that the unfilled part of the buffer is initialized.

### Safety

All the elements of the buffer must be initialized.

## `unfilled`

```rust
pub fn unfilled<'this>(&'this mut self) -> BorrowedCursor<'this, T>
```

`impl<'data, T: Copy> BorrowedBuf<'data, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns a cursor over the unfilled part of the buffer.

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L103).
