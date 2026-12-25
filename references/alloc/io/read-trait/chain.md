# `Read`: `chain`

```rust
fn chain<R: Read>(self, next: R) -> Chain<Self, R>
where
    Self: Sized,
```

Provided. Stable since 1.0.0.

Creates an adapter which will chain this stream with another.

The returned `Read` instance will first read all bytes from this object
until EOF is encountered. Afterwards the output is equivalent to the
output of `next`.

## Examples

`File`s implement `Read`:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let f1 = File::open("foo.txt")?;
    let f2 = File::open("bar.txt")?;

    let mut handle = f1.chain(f2);
    let mut buffer = String::new();

    // read the value into a String. We could use any Read method here,
    // this is just one example.
    handle.read_to_string(&mut buffer)?;
    Ok(())
}
```

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L559).
