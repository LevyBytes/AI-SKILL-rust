# `Write`: `by_ref`

```rust
fn by_ref(&mut self) -> &mut Self
where
    Self: Sized,
```

Provided. Stable since 1.0.0.

Creates a "by reference" adapter for this instance of `Write`.

The returned adapter also implements `Write` and will simply borrow this
current writer.

## Examples

```rust,no_run
use std::io::Write;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let mut buffer = File::create("foo.txt")?;

    let reference = buffer.by_ref();

    // we can use reference just like our original buffer
    reference.write_all(b"some bytes")?;
    Ok(())
}
```

Source: [`write.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/write.rs#L361).
