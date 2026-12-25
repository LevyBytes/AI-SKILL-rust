# `std::os::unix::net::UnixDatagram`: `shutdown`

```rust
pub fn shutdown(&self, how: Shutdown) -> Result<()>
```

`impl UnixDatagram`. Stable since 1.10.0.

Shut down the read, write, or both halves of this connection.

[Pending and future I/O calls return at once](../unix-stream-struct/shutdown.md).

```rust,ignore
use std::os::unix::net::UnixDatagram;
use std::net::Shutdown;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.shutdown(Shutdown::Both).expect("shutdown function failed");
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L922).
