# `std::os::unix::net::UnixDatagram`: `send`, `send_to` and `send_to_addr`

## `send`

```rust
pub fn send(&self, buf: &[u8]) -> Result<usize>
```

`impl UnixDatagram`. Stable since 1.10.0.

Sends data on the socket to the socket's peer.

The peer address may be set by the `connect` method, and this method
will return an error if the socket has not already been connected.

On success, returns the number of bytes written.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.connect("/some/sock").expect("Couldn't connect");
    sock.send(b"omelette au fromage").expect("send_to function failed");
    Ok(())
}
```

## `send_to`

```rust
pub fn send_to<P: AsRef<Path>>(&self, buf: &[u8], path: P) -> Result<usize>
```

`impl UnixDatagram`. Stable since 1.10.0.

Sends data on the socket to the specified address.

On success, returns the number of bytes written.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.send_to(b"omelette au fromage", "/some/sock").expect("send_to function failed");
    Ok(())
}
```

## `send_to_addr`

```rust
pub fn send_to_addr(&self, buf: &[u8], socket_addr: &SocketAddr) -> Result<usize>
```

`impl UnixDatagram`. Stable since 1.70.0.

Sends data on the socket to the specified [SocketAddr](../socket-addr-struct/socket-addr-struct.md).

On success, returns the number of bytes written.

### Examples

```rust,ignore
use std::os::unix::net::{UnixDatagram};

fn main() -> std::io::Result<()> {
    let bound = UnixDatagram::bind("/path/to/socket")?;
    let addr = bound.local_addr()?;

    let sock = UnixDatagram::unbound()?;
    sock.send_to_addr(b"bacon egg and cheese", &addr).expect("send_to_addr function failed");
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L604).
