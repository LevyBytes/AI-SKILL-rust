# `clippy::unbuffered_bytes` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.87.0.

Message: calling .bytes() is very inefficient when data is not in memory

## What it does

Checks for calls to `Read::bytes` on types which don't implement `BufRead`.

## Why is this bad?

The default implementation calls `read` for each byte, which can be very inefficient for data that's not in memory, such as `File`.

## Example

```rust,no_run
use std::io::Read;
use std::fs::File;
let file = File::open("./bytes.txt").unwrap();
file.bytes();
```

Use instead:

```rust,no_run
use std::io::{BufReader, Read};
use std::fs::File;
let file = BufReader::new(File::open("./bytes.txt").unwrap());
file.bytes();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4135).
