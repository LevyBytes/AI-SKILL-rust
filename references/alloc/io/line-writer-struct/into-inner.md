# `LineWriter`: `into_inner`

```rust
pub fn into_inner(self) -> Result<W, IntoInnerError<LineWriter<W>>>
```

`impl<W: Write> LineWriter<W>`. Stable since 1.0.0.

Unwraps this `LineWriter`, returning the underlying writer.

The internal buffer is written out before returning the writer.

## Errors

An [`Err`](../../../core/result/result-enum/result-enum.md) will be returned if an error occurs while flushing the buffer.

## Examples

```rust,no_run
use std::fs::File;
use std::io::LineWriter;

fn main() -> std::io::Result<()> {
    let file = File::create("poem.txt")?;

    let writer: LineWriter<File> = LineWriter::new(file);

    let file: File = writer.into_inner()?;
    Ok(())
}
```

Source: [`linewriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/linewriter.rs#L164).
