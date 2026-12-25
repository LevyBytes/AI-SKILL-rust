# `Write`: `write_all`

```rust
fn write_all(&mut self, buf: &[u8]) -> Result<()>
```

Provided. Stable since 1.0.0.

Attempts to write an entire buffer into this writer.

This method will continuously call [`write`](write.md) until there is no more data
to be written or an error of non-[`ErrorKind::Interrupted`](../error-kind-enum/error-kind-enum.md) kind is
returned. This method will not return until the entire buffer has been
successfully written or such an error occurs. The first error that is
not of [`ErrorKind::Interrupted`](../error-kind-enum/error-kind-enum.md) kind generated from this method will be
returned.

If the buffer contains no data, this will never call [`write`](write.md).

## Errors

This function will return the first error of
non-[`ErrorKind::Interrupted`](../error-kind-enum/error-kind-enum.md) kind that [`write`](write.md) returns.

## Examples

```rust,no_run
use std::io::prelude::*;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let mut buffer = File::create("foo.txt")?;

    buffer.write_all(b"some bytes")?;
    Ok(())
}
```

Source: [`write.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/write.rs#L214).
