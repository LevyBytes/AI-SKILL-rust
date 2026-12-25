# `IoSlice`: `as_slice`

```rust
pub const fn as_slice(self) -> &'a [u8]
```

`impl<'a> IoSlice<'a>`. Nightly-only: `io_slice_as_bytes`.

Get the underlying bytes as a slice with the original lifetime.

This doesn't borrow from `self`, so is less restrictive than calling
`.deref()`, which does.

## Examples

```rust
#![feature(io_slice_as_bytes)]
use std::io::IoSlice;

let data = b"abcdef";

let mut io_slice = IoSlice::new(data);
let tail = &io_slice.as_slice()[3..];

// This works because `tail` doesn't borrow `io_slice`
io_slice = IoSlice::new(tail);

assert_eq!(io_slice.as_slice(), b"def");
```

Source: [`io_slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/io_slice.rs#L332).
