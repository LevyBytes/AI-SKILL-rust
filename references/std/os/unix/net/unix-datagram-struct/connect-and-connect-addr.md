# `std::os::unix::net::UnixDatagram`: `connect` and `connect_addr`

## `connect`

```rust
pub fn connect<P: AsRef<Path>>(&self, path: P) -> Result<()>
```

`impl UnixDatagram`. Stable since 1.10.0.

Connects the socket to the specified path address.

The [`send`](send-send-to-and-send-to-addr.md#send) method may be used to send data to the specified address.
[`recv`](recv-and-recv-from.md#recv) and [`recv_from`](recv-and-recv-from.md#recv_from) will only receive data from that address.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    match sock.connect("/path/to/the/socket") {
        Ok(sock) => sock,
        Err(e) => {
            println!("Couldn't connect: {e:?}");
            return Err(e)
        }
    };
    Ok(())
}
```

## `connect_addr`

```rust
pub fn connect_addr(&self, socket_addr: &SocketAddr) -> Result<()>
```

`impl UnixDatagram`. Stable since 1.70.0.

Connects the socket to an address.

### Examples

```rust,ignore
use std::os::unix::net::{UnixDatagram};

fn main() -> std::io::Result<()> {
    let bound = UnixDatagram::bind("/path/to/socket")?;
    let addr = bound.local_addr()?;

    let sock = UnixDatagram::unbound()?;
    match sock.connect_addr(&addr) {
        Ok(sock) => sock,
        Err(e) => {
            println!("Couldn't connect: {e:?}");
            return Err(e)
        }
    };
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L218).
