# `std::os::unix::net::UnixDatagram`: `recv` and `recv_from`

## `recv_from`

```rust
pub fn recv_from(&self, buf: &mut [u8]) -> Result<(usize, SocketAddr)>
```

`impl UnixDatagram`. Stable since 1.10.0.

Receives data from the socket.

On success, returns the number of bytes read and the address from
whence the data came.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    let mut buf = vec![0; 10];
    let (size, sender) = sock.recv_from(buf.as_mut_slice())?;
    println!("received {size} bytes from {sender:?}");
    Ok(())
}
```

## `recv`

```rust
pub fn recv(&self, buf: &mut [u8]) -> Result<usize>
```

`impl UnixDatagram`. Stable since 1.10.0.

Receives data from the socket.

On success, returns the number of bytes read.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::bind("/path/to/the/socket")?;
    let mut buf = vec![0; 10];
    sock.recv(buf.as_mut_slice()).expect("recv function failed");
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L376).
