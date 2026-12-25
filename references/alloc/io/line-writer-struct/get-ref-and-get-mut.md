# `LineWriter`: reaching the underlying writer with `get_ref` and `get_mut`

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut W
```

`impl<W: Write> LineWriter<W>`. Stable since 1.0.0.

Gets a mutable reference to the underlying writer.

Caution must be taken when calling methods on the mutable reference
returned as extra writes could corrupt the output stream.

### Examples

```rust,no_run
use std::fs::File;
use std::io::LineWriter;

fn main() -> std::io::Result<()> {
    let file = File::create("poem.txt")?;
    let mut file = LineWriter::new(file);

    // we can use reference just like file
    let reference = file.get_mut();
    Ok(())
}
```

## `get_ref`

```rust
pub fn get_ref(&self) -> &W
```

`impl<W: ?Sized + Write> LineWriter<W>`. Stable since 1.0.0.

Gets a reference to the underlying writer.

### Examples

```rust,no_run
use std::fs::File;
use std::io::LineWriter;

fn main() -> std::io::Result<()> {
    let file = File::create("poem.txt")?;
    let file = LineWriter::new(file);

    let reference = file.get_ref();
    Ok(())
}
```

Source: [`linewriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/linewriter.rs#L136).
