# `Read`: `take`

```rust
fn take(self, limit: u64) -> Take<Self>
where
    Self: Sized,
```

Provided. Stable since 1.0.0.

Creates an adapter which will read at most `limit` bytes from it.

This function returns a new instance of `Read` which will read at most
`limit` bytes, after which it will always return EOF ([`Ok(0)`](../../../core/result/result-enum/result-enum.md)). Any
read errors will not count towards the number of bytes read and future
calls to [`read()`](read.md) may succeed.

## Examples

`File`s implement `Read`:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let f = File::open("foo.txt")?;
    let mut buffer = [0; 5];

    // read at most five bytes
    let mut handle = f.take(5);

    handle.read(&mut buffer)?;
    Ok(())
}
```

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L597).
