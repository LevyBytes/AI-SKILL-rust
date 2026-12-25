# `Write`: `write_vectored` and `is_write_vectored`

## `write_vectored`

```rust
fn write_vectored(&mut self, bufs: &[IoSlice<'_>]) -> Result<usize>
```

Provided. Stable since 1.36.0.

Like [`write`](write.md), except that it writes from a slice of buffers.

Data is copied from each buffer in order, with the final buffer
read from possibly being only partially consumed. This method must
behave as a call to [`write`](write.md) with the buffers concatenated would.

The default implementation calls [`write`](write.md) with either the first nonempty
buffer provided, or an empty one if none exists.

### Examples

```rust,no_run
use std::io::IoSlice;
use std::io::prelude::*;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let data1 = [1; 8];
    let data2 = [15; 8];
    let io_slice1 = IoSlice::new(&data1);
    let io_slice2 = IoSlice::new(&data2);

    let mut buffer = File::create("foo.txt")?;

    // Writes some prefix of the byte string, not necessarily all of it.
    buffer.write_vectored(&[io_slice1, io_slice2])?;
    Ok(())
}
```

## `is_write_vectored`

```rust
fn is_write_vectored(&self) -> bool
```

Provided. Nightly-only: `can_vector`.

Determines if this `Write`r has an efficient [`write_vectored`](#write_vectored)
implementation.

If a `Write`r does not override the default [`write_vectored`](#write_vectored)
implementation, code using it may want to avoid the method all together
and coalesce writes into a single buffer for higher performance.

The default implementation returns `false`.

Source: [`write.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/write.rs#L135).
