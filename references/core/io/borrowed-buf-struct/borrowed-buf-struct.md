# `std::io::BorrowedBuf` struct

`std::io::BorrowedBuf`, also `core::io::BorrowedBuf`.

```rust
pub struct BorrowedBuf<'data, T> { /* private fields */ }
```

Nightly-only: `core_io_borrowed_buf`.

A borrowed buffer of initially uninitialized elements, which is incrementally filled.

This type makes it safer to work with `MaybeUninit` buffers, such as to read into a buffer
without having to initialize it first. It tracks the region of elements that have been filled
and whether the unfilled region was initialized.

In summary, the contents of the buffer can be visualized as:

```not_rust
[                capacity                ]
[ filled | unfilled (may be initialized) ]
```

A `BorrowedBuf` is created around some existing elements (or capacity for elements) via a unique
reference (`&mut`). The `BorrowedBuf` can be configured (e.g., using `clear` or `set_init`), but
cannot be directly written. To write into the buffer, use `unfilled` to create a
`BorrowedCursor`. The cursor has write-only access to the unfilled portion of the buffer (you
can think of it as a write-only iterator).

The lifetime `'data` is a bound on the lifetime of the underlying elements.

The type is most commonly used to manage bytes, but can manage any type of elements.

## Trait implementations

```rust
impl<T> Debug for BorrowedBuf<'_, T>
impl<'data, T: Copy> From<&'data mut [T]> for BorrowedBuf<'data, T>
impl<'data, T: Copy> From<&'data mut [MaybeUninit<T>]> for BorrowedBuf<'data, T>
impl<'data, T: Copy> From<BorrowedCursor<'data, T>> for BorrowedBuf<'data, T>
```

Source: [`borrowed_buf.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/borrowed_buf.rs#L29).
