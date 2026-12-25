# `IoSliceMut`: `new`

```rust
pub fn new(buf: &'a mut [u8]) -> IoSliceMut<'a>
```

`impl<'a> IoSliceMut<'a>`. Stable since 1.36.0.

Creates a new `IoSliceMut` wrapping a byte slice.

## Panics

Panics on Windows if the slice is larger than 4GB.

Source: [`io_slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/io_slice.rs#L60).
