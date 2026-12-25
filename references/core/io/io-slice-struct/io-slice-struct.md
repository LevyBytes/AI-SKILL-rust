# `std::io::IoSlice` struct

`std::io::IoSlice`, also `core::io::IoSlice`.

```rust
#[repr(transparent)]
pub struct IoSlice<'a>(/* private fields */);
```

Stable since 1.36.0.

A buffer type used with `Write::write_vectored`.

It is semantically a wrapper around a `&[u8]`, but is guaranteed to be
ABI compatible with the `iovec` type on Unix platforms and `WSABUF` on
Windows.

## Trait implementations

```rust
impl<'a> Copy for IoSlice<'a>
impl<'a> Clone for IoSlice<'a>
impl<'a> Send for IoSlice<'a>
impl<'a> Sync for IoSlice<'a>
impl<'a> Debug for IoSlice<'a>
impl<'a> Deref for IoSlice<'a>
```

Source: [`io_slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/io_slice.rs#L195).
