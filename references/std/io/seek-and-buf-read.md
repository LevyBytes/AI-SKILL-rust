# `std::io` module: `Seek` and `BufRead`

## Seek and BufRead

Beyond that, there are two important traits that are provided: [`Seek`](../../core/io/seek-trait/seek-trait.md)
and [`BufRead`](../../alloc/io/buf-read-trait/buf-read-trait.md). Both of these build on top of a reader to control
how the reading happens. [`Seek`](../../core/io/seek-trait/seek-trait.md) lets you control where the next byte is
coming from:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::io::SeekFrom;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let mut buffer = [0; 10];

    // skip to the last 10 bytes of the file
    f.seek(SeekFrom::End(-10))?;

    // read up to 10 bytes
    let n = f.read(&mut buffer)?;

    println!("The bytes: {:?}", &buffer[..n]);
    Ok(())
}
```

[`BufRead`](../../alloc/io/buf-read-trait/buf-read-trait.md) uses an internal buffer to provide a number of other ways to read, but
to show it off, we'll need to talk about buffers in general. Keep reading!

Source: [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/mod.rs).
