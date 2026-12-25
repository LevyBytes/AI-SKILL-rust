# `Stderr`: `lock`

```rust
pub fn lock(&self) -> StderrLock<'static>
```

`impl Stderr`. Stable since 1.0.0.

Locks this handle to the standard error stream, returning a writable
guard.

The lock is released when the returned lock goes out of scope. The
returned guard also implements the [`Write`](../../../core/io/write-trait/write-trait.md) trait for writing data.

## Examples

```rust
use std::io::{self, Write};

fn foo() -> io::Result<()> {
    let stderr = io::stderr();
    let mut handle = stderr.lock();

    handle.write_all(b"hello world")?;

    Ok(())
}
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L1033).
