# `std::io` module: iterator types such as `Lines`

## Iterator types

A large number of the structures provided by `std::io` are for various
ways of iterating over I/O. For example, [`Lines`](../../alloc/io/lines-struct.md) is used to split over
lines:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::io::BufReader;
use std::fs::File;

fn main() -> io::Result<()> {
    let f = File::open("foo.txt")?;
    let reader = BufReader::new(f);

    for line in reader.lines() {
        println!("{}", line?);
    }
    Ok(())
}
```

Source: [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/mod.rs).
