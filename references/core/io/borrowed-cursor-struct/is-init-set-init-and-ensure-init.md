# `BorrowedCursor`: `is_init`, `set_init` and `ensure_init`

## `is_init`

```rust
pub fn is_init(&self) -> bool
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `borrowed_buf_init`.

Returns `true` if the buffer is initialized.

## `set_init`

```rust
pub unsafe fn set_init(&mut self)
```

`impl<'a, T: Copy> BorrowedCursor<'a, T>`. Nightly-only: `borrowed_buf_init`.

Set the buffer as fully initialized.

### Safety

All the elements of the cursor must be initialized.

## `ensure_init`

```rust
pub fn ensure_init(&mut self) -> &mut [T]
```

`impl<'a, T: Default + Copy> BorrowedCursor<'a, T>`. Nightly-only: `borrowed_buf_init`.

Initializes all elements in the cursor with their default value and
returns them.

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L337).
