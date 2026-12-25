# `Write`: the `write` method and the count it returns

```rust
fn write(&mut self, buf: &[u8]) -> Result<usize>
```

Required. Stable since 1.0.0.

Writes a buffer into this writer, returning how many bytes were written.

This function will attempt to write the entire contents of `buf`, but
the entire write might not succeed, or the write may also generate an
error. Typically, a call to `write` represents one attempt to write to
any wrapped object.

Calls to `write` are not guaranteed to block waiting for data to be
written, and a write which would otherwise block can be indicated through
an [`Err`](../../result/result-enum/result-enum.md) variant.

If this method consumed `n > 0` bytes of `buf` it must return [`Ok(n)`](../../result/result-enum/result-enum.md).
If the return value is `Ok(n)` then `n` must satisfy `n <= buf.len()`.
A return value of `Ok(0)` typically means that the underlying object is
no longer able to accept bytes and will likely not be able to in the
future as well, or that the buffer provided is empty.

## Errors

Each call to `write` may generate an I/O error indicating that the
operation could not be completed. If an error is returned then no bytes
in the buffer were written to this writer.

It is **not** considered an error if the entire buffer could not be
written to this writer.

An error of the [`ErrorKind::Interrupted`](../error-kind-enum/error-kind-enum.md) kind is non-fatal and the
write operation should be retried if there is nothing else to do.

## Examples

```rust,no_run
use std::io::prelude::*;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let mut buffer = File::create("foo.txt")?;

    // Writes some prefix of the byte string, not necessarily all of it.
    buffer.write(b"some bytes")?;
    Ok(())
}
```

Source: [`write.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/write.rs#L101).
