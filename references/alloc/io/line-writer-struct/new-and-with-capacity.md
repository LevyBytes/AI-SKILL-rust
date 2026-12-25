# `LineWriter`: creating one with `new` and `with_capacity`

## `new`

```rust
pub fn new(inner: W) -> LineWriter<W>
```

`impl<W: Write> LineWriter<W>`. Stable since 1.0.0.

Creates a new `LineWriter`.

### Examples

```rust,no_run
use std::fs::File;
use std::io::LineWriter;

fn main() -> std::io::Result<()> {
    let file = File::create("poem.txt")?;
    let file = LineWriter::new(file);
    Ok(())
}
```

## `with_capacity`

```rust
pub fn with_capacity(capacity: usize, inner: W) -> LineWriter<W>
```

`impl<W: Write> LineWriter<W>`. Stable since 1.0.0.

Creates a new `LineWriter` with at least the specified capacity for the
internal buffer.

### Examples

```rust,no_run
use std::fs::File;
use std::io::LineWriter;

fn main() -> std::io::Result<()> {
    let file = File::create("poem.txt")?;
    let file = LineWriter::with_capacity(100, file);
    Ok(())
}
```

Source: [`linewriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/linewriter.rs#L89).
