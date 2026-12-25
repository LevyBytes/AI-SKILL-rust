# `Stdin`: `lock`

```rust
pub fn lock(&self) -> StdinLock<'static>
```

`impl Stdin`. Stable since 1.0.0.

Locks this handle to the standard input stream, returning a readable
guard.

The lock is released when the returned lock goes out of scope. The
returned guard also implements the [`Read`](../../../alloc/io/read-trait/read-trait.md) and [`BufRead`](../../../alloc/io/buf-read-trait/buf-read-trait.md) traits for
accessing the underlying data.

## Examples

```rust,no_run
use std::io::{self, BufRead};

fn main() -> io::Result<()> {
    let mut buffer = String::new();
    let stdin = io::stdin();
    let mut handle = stdin.lock();

    handle.read_line(&mut buffer)?;
    Ok(())
}
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L394).
