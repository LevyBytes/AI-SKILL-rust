# `std::io::BufRead` trait

`std::io::BufRead`, also `alloc::io::BufRead`.

```rust
pub trait BufRead: Read
```

Stable since 1.0.0.

A `BufRead` is a type of [`Read`](../read-trait/read-trait.md)er which has an internal buffer, allowing it
to perform extra ways of reading.

For example, reading line-by-line is inefficient without using a buffer, so
if you want to read by line, you'll need `BufRead`, which includes a
[`read_line`](read-line.md) method as well as a [`lines`](lines.md) iterator.

## Examples

A locked standard input implements `BufRead`:

```rust,no_run
use std::io;
use std::io::prelude::*;

let stdin = io::stdin();
for line in stdin.lock().lines() {
    println!("{}", line?);
}
# std::io::Result::Ok(())
```

If you have something that implements [`Read`](../read-trait/read-trait.md), you can use the `BufReader`
type to turn it into a `BufRead`.

For example, `File` implements [`Read`](../read-trait/read-trait.md), but not `BufRead`.
`BufReader` to the rescue!

```rust,no_run
use std::io::{self, BufReader};
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let f = File::open("foo.txt")?;
    let f = BufReader::new(f);

    for line in f.lines() {
        let line = line?;
        println!("{line}");
    }

    Ok(())
}
```

Source: [`buf_read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buf_read.rs#L57).
