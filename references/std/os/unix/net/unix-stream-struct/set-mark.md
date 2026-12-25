# `std::os::unix::net::UnixStream`: `set_mark`

```rust
pub fn set_mark(&self, mark: u32) -> Result<()>
```

`impl UnixStream`. Nightly-only: `unix_set_mark`.

Set the id of the socket for network filtering purpose

```rust,ignore
#![feature(unix_set_mark)]
use std::os::unix::net::UnixStream;

fn main() -> std::io::Result<()> {
    let sock = UnixStream::connect("/tmp/sock")?;
    sock.set_mark(32)?;
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L453).
