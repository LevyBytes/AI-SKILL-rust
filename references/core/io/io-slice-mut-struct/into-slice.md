# `IoSliceMut`: `into_slice`

```rust
pub const fn into_slice(self) -> &'a mut [u8]
```

`impl<'a> IoSliceMut<'a>`. Nightly-only: `io_slice_as_bytes`.

Get the underlying bytes as a mutable slice with the original lifetime.

## Examples

```rust
#![feature(io_slice_as_bytes)]
use std::io::IoSliceMut;

let mut data = *b"abcdef";
let io_slice = IoSliceMut::new(&mut data);
io_slice.into_slice()[0] = b'A';

assert_eq!(&data, b"Abcdef");
```

Source: [`io_slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/io_slice.rs#L164).
