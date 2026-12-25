# `Write`: `flush`

```rust
fn flush(&mut self) -> Result<()>
```

Required. Stable since 1.0.0.

Flushes this output stream, ensuring that all intermediately buffered
contents reach their destination.

## Errors

It is considered an error if not all bytes could be written due to
I/O errors or EOF being reached.

## Examples

```rust,no_run
use std::io::prelude::*;
use std::io::BufWriter;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let mut buffer = BufWriter::new(File::create("foo.txt")?);

    buffer.write_all(b"some bytes")?;
    buffer.flush()?;
    Ok(())
}
```

Source: [`write.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/write.rs#L178).
