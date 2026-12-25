# `BorrowedCursor`: writing in place with `as_mut`, `advance` and `advance_checked`

## `as_mut`

```rust
pub unsafe fn as_mut(&mut self) -> &mut [MaybeUninit<T>]
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns a mutable reference to the whole cursor.

### Safety

The caller must not uninitialize any elements of the cursor if it is initialized.

## `advance_checked`

```rust
pub fn advance_checked(&mut self, n: usize) -> &mut Self
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `borrowed_buf_init`.

Advances the cursor by asserting that `n` elements have been filled.

After advancing, the `n` elements are no longer accessible via the cursor and can only be
accessed via the underlying buffer. I.e., the buffer's filled portion grows by `n` elements
and its unfilled portion (and the capacity of this cursor) shrinks by `n` elements.

If less than `n` elements initialized (by the cursor's point of view), `set_init` should be
called first.

### Panics

Panics if there are less than `n` elements initialized.

## `advance`

```rust
pub unsafe fn advance(&mut self, n: usize) -> &mut Self
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `core_io_borrowed_buf`.

Advances the cursor by asserting that `n` elements have been filled.

After advancing, the `n` elements are no longer accessible via the cursor and can only be
accessed via the underlying buffer. I.e., the buffer's filled portion grows by `n` elements
and its unfilled portion (and the capacity of this cursor) shrinks by `n` elements.

### Safety

The caller must ensure that the first `n` elements of the cursor have been initialized.

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L359).
