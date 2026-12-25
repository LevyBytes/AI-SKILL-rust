# `Stdout`: `lock`

```rust
pub fn lock(&self) -> StdoutLock<'static>
```

`impl Stdout`. Stable since 1.0.0.

Locks this handle to the standard output stream, returning a writable
guard.

The lock is released when the returned lock goes out of scope. The
returned guard also implements the `Write` trait for writing data.

## Examples

```rust,no_run
use std::io::{self, Write};

fn main() -> io::Result<()> {
    let mut stdout = io::stdout().lock();

    stdout.write_all(b"hello world")?;

    Ok(())
}
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L789).
