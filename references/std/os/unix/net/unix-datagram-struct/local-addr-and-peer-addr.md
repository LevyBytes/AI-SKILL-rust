# `std::os::unix::net::UnixDatagram`: `local_addr` and `peer_addr`

## `local_addr`

```rust
pub fn local_addr(&self) -> Result<SocketAddr>
```

`impl UnixDatagram`. Stable since 1.10.0.

Returns the address of this socket.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::bind("/path/to/the/socket")?;
    let addr = sock.local_addr().expect("Couldn't get local address");
    Ok(())
}
```

## `peer_addr`

```rust
pub fn peer_addr(&self) -> Result<SocketAddr>
```

`impl UnixDatagram`. Stable since 1.10.0.

Returns the address of this socket's peer.

The [`connect`](connect-and-connect-addr.md#connect) method will connect the socket to a peer.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.connect("/path/to/the/socket")?;

    let addr = sock.peer_addr().expect("Couldn't get peer address");
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L300).
