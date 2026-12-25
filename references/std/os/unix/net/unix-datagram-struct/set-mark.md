# `std::os::unix::net::UnixDatagram`: `set_mark`

```rust
pub fn set_mark(&self, mark: u32) -> Result<()>
```

`impl UnixDatagram`. Nightly-only: `unix_set_mark`.

Set the id of the socket for network filtering purpose

```rust,ignore
#![feature(unix_set_mark)]
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.set_mark(32)?;
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L879).
