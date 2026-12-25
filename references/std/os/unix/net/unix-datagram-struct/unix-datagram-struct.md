# `std::os::unix::net::UnixDatagram` struct

`std::os::unix::net::UnixDatagram`.

```rust
pub struct UnixDatagram(/* private fields */);
```

Stable since 1.10.0.

A Unix datagram socket.

## Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let socket = UnixDatagram::bind("/path/to/my/socket")?;
    socket.send_to(b"hello world", "/path/to/other/socket")?;
    let mut buf = [0; 100];
    let (count, address) = socket.recv_from(&mut buf)?;
    println!("socket {:?} sent {:?}", address, &buf[..count]);
    Ok(())
}
```

## Trait implementations

```rust
impl Debug for UnixDatagram
impl AsRawFd for UnixDatagram
impl FromRawFd for UnixDatagram
impl IntoRawFd for UnixDatagram
impl AsFd for UnixDatagram
impl From<UnixDatagram> for OwnedFd
impl From<OwnedFd> for UnixDatagram
impl UnixSocketExt for UnixDatagram
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L63).
