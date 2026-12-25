# `std::io` module: functions such as `io::copy`

## Functions

There are a number of [functions](readers-and-writers.md) that offer access to various
features. For example, we can use three of these functions to copy everything
from standard input to standard output:

```rust,no_run
use std::io;

fn main() -> io::Result<()> {
    io::copy(&mut io::stdin(), &mut io::stdout())?;
    Ok(())
}
```

Source: [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/mod.rs).
