# `BufReader`: `into_inner`

```rust
pub fn into_inner(self) -> R
where
    R: Sized,
```

`impl<R: ?Sized> BufReader<R>`. Stable since 1.0.0.

Unwraps this `BufReader<R>`, returning the underlying reader.

Note that any leftover data in the internal buffer is lost. Therefore,
a following read from the underlying reader may lead to data loss.

## Examples

```rust,no_run
use std::io::BufReader;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f1 = File::open("log.txt")?;
    let reader = BufReader::new(f1);

    let f2 = reader.into_inner();
    Ok(())
}
```

Source: [`bufreader.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufreader.rs#L282).
