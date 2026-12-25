# `BufRead`: `has_data_left`

```rust
fn has_data_left(&mut self) -> Result<bool>
```

Provided. Nightly-only: `buf_read_has_data_left`.

Checks if there is any data left to be `read`.

This function may fill the buffer to check for data,
so this function returns `Result<bool>`, not `bool`.

The default implementation calls `fill_buf` and checks that the
returned slice is empty (which means that there is no data left,
since EOF is reached).

## Errors

This function will return an I/O error if a [`Read`](../read-trait/read-trait.md) method was called, but returned an error.

Examples

```rust
#![feature(buf_read_has_data_left)]
use std::io;
use std::io::prelude::*;

let stdin = io::stdin();
let mut stdin = stdin.lock();

while stdin.has_data_left()? {
    let mut line = String::new();
    stdin.read_line(&mut line)?;
    // work with line
    println!("{line:?}");
}
# std::io::Result::Ok(())
```

Source: [`buf_read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buf_read.rs#L144).
