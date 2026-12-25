# `std::io::IoSliceMut` struct

`std::io::IoSliceMut`, also `core::io::IoSliceMut`.

```rust
#[repr(transparent)]
pub struct IoSliceMut<'a>(/* private fields */);
```

Stable since 1.36.0.

A buffer type used with `Read::read_vectored`.

It is semantically a wrapper around a `&mut [u8]`, but is guaranteed to be
ABI compatible with the `iovec` type on Unix platforms and `WSABUF` on
Windows.

## Trait implementations

```rust
impl<'a> Send for IoSliceMut<'a>
impl<'a> Sync for IoSliceMut<'a>
impl<'a> Debug for IoSliceMut<'a>
impl<'a> Deref for IoSliceMut<'a>
impl<'a> DerefMut for IoSliceMut<'a>
```

Source: [`io_slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/io_slice.rs#L37).
