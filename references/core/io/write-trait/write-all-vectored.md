# `Write`: `write_all_vectored`

```rust
fn write_all_vectored(&mut self, bufs: &mut [IoSlice<'_>]) -> Result<()>
```

Provided. Nightly-only: `write_all_vectored`.

Attempts to write multiple buffers into this writer.

This method will continuously call [`write_vectored`](write-vectored-and-is-write-vectored.md#write_vectored) until there is no
more data to be written or an error of non-[`ErrorKind::Interrupted`](../error-kind-enum/error-kind-enum.md)
kind is returned. This method will not return until all buffers have
been successfully written or such an error occurs. The first error that
is not of [`ErrorKind::Interrupted`](../error-kind-enum/error-kind-enum.md) kind generated from this method
will be returned.

If the buffer contains no data, this will never call [`write_vectored`](write-vectored-and-is-write-vectored.md#write_vectored).

## Notes

Unlike [`write_vectored`](write-vectored-and-is-write-vectored.md#write_vectored), this takes a *mutable* reference to
a slice of [`IoSlice`](../io-slice-struct/io-slice-struct.md)s, not an immutable one. That's because we need to
modify the slice to keep track of the bytes already written.

Once this function returns, the contents of `bufs` are unspecified, as
this depends on how many calls to [`write_vectored`](write-vectored-and-is-write-vectored.md#write_vectored) were necessary. It is
best to understand this function as taking ownership of `bufs` and to
not use `bufs` afterwards. The underlying buffers, to which the
[`IoSlice`](../io-slice-struct/io-slice-struct.md)s point (but not the [`IoSlice`](../io-slice-struct/io-slice-struct.md)s themselves), are unchanged and
can be reused.

## Examples

```rust
#![feature(write_all_vectored)]
# fn main() -> std::io::Result<()> {

use std::io::{Write, IoSlice};

let mut writer = Vec::new();
let bufs = &mut [
    IoSlice::new(&[1]),
    IoSlice::new(&[2, 3]),
    IoSlice::new(&[4, 5, 6]),
];

writer.write_all_vectored(bufs)?;
// Note: the contents of `bufs` is now undefined, see the Notes section.

assert_eq!(writer, &[1, 2, 3, 4, 5, 6]);
# Ok(()) }
```

Source: [`write.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/write.rs#L278).
