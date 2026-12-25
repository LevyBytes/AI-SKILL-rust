# `Read`: `by_ref`

```rust
fn by_ref(&mut self) -> &mut Self
where
    Self: Sized,
```

Provided. Stable since 1.0.0.

Creates a "by reference" adapter for this instance of `Read`.

The returned adapter also implements `Read` and will simply borrow this
current reader.

## Examples

`File`s implement `Read`:

```rust,no_run
use std::io;
use std::io::Read;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let mut buffer = Vec::new();
    let mut other_buffer = Vec::new();

    {
        let reference = f.by_ref();

        // read at most 5 bytes
        reference.take(5).read_to_end(&mut buffer)?;

    } // drop our &mut reference so we can use f again

    // original file still usable, read the rest
    f.read_to_end(&mut other_buffer)?;
    Ok(())
}
```

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L473).
