# `std::os::unix::net::UnixStream`: `shutdown`

```rust
pub fn shutdown(&self, how: Shutdown) -> Result<()>
```

`impl UnixStream`. Stable since 1.10.0.

Shuts down the read, write, or both halves of this connection.

This function will cause all pending and future I/O calls on the
specified portions to immediately return with an appropriate value
(see the documentation of [`Shutdown`](../../../../net/shutdown-enum.md)).

## Examples

```rust,ignore
use std::os::unix::net::UnixStream;
use std::net::Shutdown;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    socket.shutdown(Shutdown::Both).expect("shutdown function failed");
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L501).
