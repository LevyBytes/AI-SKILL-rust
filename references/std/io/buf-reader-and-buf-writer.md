# `std::io` module: buffering with `BufReader` and `BufWriter`

## BufReader and BufWriter

Byte-based interfaces are unwieldy and can be inefficient, as we'd need to be
making near-constant calls to the operating system. To help with this,
`std::io` comes with two structs, [`BufReader`](../../alloc/io/buf-reader-struct/buf-reader-struct.md) and [`BufWriter`](../../alloc/io/buf-writer-struct/buf-writer-struct.md), which wrap
readers and writers. The wrapper uses a buffer, reducing the number of
calls and providing nicer methods for accessing exactly what you want.

For example, [`BufReader`](../../alloc/io/buf-reader-struct/buf-reader-struct.md) works with the [`BufRead`](../../alloc/io/buf-read-trait/buf-read-trait.md) trait to add extra
methods to any reader:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::io::BufReader;
use std::fs::File;

fn main() -> io::Result<()> {
    let f = File::open("foo.txt")?;
    let mut reader = BufReader::new(f);
    let mut buffer = String::new();

    // read a line into buffer
    reader.read_line(&mut buffer)?;

    println!("{buffer}");
    Ok(())
}
```

[`BufWriter`](../../alloc/io/buf-writer-struct/buf-writer-struct.md) doesn't add any new ways of writing; it just buffers every call
to [`write`](../../core/io/write-trait/write.md):

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::io::BufWriter;
use std::fs::File;

fn main() -> io::Result<()> {
    let f = File::create("foo.txt")?;
    {
        let mut writer = BufWriter::new(f);

        // write a byte to the buffer
        writer.write(&[42])?;

    } // the buffer is flushed once writer goes out of scope

    Ok(())
}
```

Source: [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/mod.rs).
