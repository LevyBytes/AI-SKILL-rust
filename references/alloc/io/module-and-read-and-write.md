# `std::io`: the module and its `Read` and `Write` traits

## `alloc::io` module

Module `alloc::io`.

Nightly-only: `alloc_io`.

Traits, helpers, and type definitions for core I/O functionality.

The `io` module contains a number of common things you'll need
when doing input and output. The most core part of this module is
the [`Read`](read-trait/read-trait.md) and [`Write`](../../core/io/write-trait/write-trait.md) traits, which provide the
most general interface for reading and writing input and output.

## Read and Write

Because they are traits, [`Read`](read-trait/read-trait.md) and [`Write`](../../core/io/write-trait/write-trait.md) are implemented by a number
of other types, and you can implement them for your types too. As such,
you'll see a few different types of I/O throughout the documentation in
this module: [`File`](../../std/fs/file-struct/file-struct.md)s, [`TcpStream`](../../std/net/tcp-stream-struct/tcp-stream-struct.md)s, and sometimes even [`Vec<T>`](../vec/vec-struct/vec-struct.md)s. For
example, [`Read`](read-trait/read-trait.md) adds a [`read`](read-trait/read.md) method, which we can use on
[`File`](../../std/fs/file-struct/file-struct.md)s:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let mut buffer = [0; 10];

    // read up to 10 bytes
    let n = f.read(&mut buffer)?;

    println!("The bytes: {:?}", &buffer[..n]);
    Ok(())
}
```

[`Read`](read-trait/read-trait.md) and [`Write`](../../core/io/write-trait/write-trait.md) are so important, implementors of the two traits have a
nickname: readers and writers. So you'll sometimes see 'a reader' instead
of 'a type that implements the [`Read`](read-trait/read-trait.md) trait'. Much easier!

Source: [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/mod.rs).
