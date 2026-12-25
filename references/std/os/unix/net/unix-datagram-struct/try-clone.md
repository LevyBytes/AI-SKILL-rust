# `std::os::unix::net::UnixDatagram`: `try_clone`

```rust
pub fn try_clone(&self) -> Result<UnixDatagram>
```

`impl UnixDatagram`. Stable since 1.10.0.

Creates a new independently owned handle to the underlying socket.

The returned `UnixDatagram` is a reference to the same socket that this
object references. Both handles can be used to accept incoming
connections and options set on one side will affect the other.

## Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::bind("/path/to/the/socket")?;
    let sock_copy = sock.try_clone().expect("try_clone failed");
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L281).
