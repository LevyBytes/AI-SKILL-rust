# `BorrowedBuf`: the filled part with `filled`, `filled_mut`, `into_filled`, `into_filled_mut` and `clear`

## `filled`

```rust
pub fn filled(&self) -> &[T]
```

`impl<'data, T: Copy> BorrowedBuf<'data, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns a shared reference to the filled portion of the buffer.

## `filled_mut`

```rust
pub fn filled_mut(&mut self) -> &mut [T]
```

`impl<'data, T: Copy> BorrowedBuf<'data, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns a mutable reference to the filled portion of the buffer.

## `into_filled`

```rust
pub fn into_filled(self) -> &'data [T]
```

`impl<'data, T: Copy> BorrowedBuf<'data, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns a shared reference to the filled portion of the buffer with its original lifetime.

## `into_filled_mut`

```rust
pub fn into_filled_mut(self) -> &'data mut [T]
```

`impl<'data, T: Copy> BorrowedBuf<'data, T>`. Nightly-only: `core_io_borrowed_buf`.

Returns a mutable reference to the filled portion of the buffer with its original lifetime.

## `clear`

```rust
pub fn clear(&mut self) -> &mut Self
```

`impl<'data, T: Copy> BorrowedBuf<'data, T>`. Nightly-only: `core_io_borrowed_buf`.

Clears the buffer, resetting the filled region to empty.

The contents of the buffer are not modified.

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L124).
