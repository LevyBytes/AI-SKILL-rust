# `IoSlice`: `new`

```rust
#[must_use]
pub fn new(buf: &'a [u8]) -> IoSlice<'a>
```

`impl<'a> IoSlice<'a>`. Stable since 1.36.0.

Creates a new `IoSlice` wrapping a byte slice.

## Panics

Panics on Windows if the slice is larger than 4GB.

Source: [`io_slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/io_slice.rs#L219).
