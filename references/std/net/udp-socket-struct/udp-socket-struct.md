# `std::net::UdpSocket` struct

`std::net::UdpSocket`.

```rust
pub struct UdpSocket(/* private fields */);
```

Stable since 1.0.0.

A UDP socket.

After creating a `UdpSocket` by [`bind`](bind.md)ing it to a socket address, data can be
[sent to](send-and-send-to.md#send_to) and [received from](recv-and-recv-from.md#recv_from) any other socket address.

Although UDP is a connectionless protocol, this implementation provides an interface
to set an address where data should be sent and received from. After setting a remote
address with [`connect`](connect.md), data can be sent to and received from that address with
[`send`](send-and-send-to.md#send) and [`recv`](recv-and-recv-from.md#recv).

As stated in the User Datagram Protocol's specification in [IETF RFC 768](https://tools.ietf.org/html/rfc768), UDP is
an unordered, unreliable protocol; refer to [`TcpListener`](../tcp-listener-struct/tcp-listener-struct.md) and [`TcpStream`](../tcp-stream-struct/tcp-stream-struct.md) for TCP
primitives.

## Examples

```rust,no_run
use std::net::UdpSocket;

fn main() -> std::io::Result<()> {
    {
        let socket = UdpSocket::bind("127.0.0.1:34254")?;

        // Receives a single datagram message on the socket. If `buf` is too small to hold
        // the message, it will be cut off.
        let mut buf = [0; 10];
        let (amt, src) = socket.recv_from(&mut buf)?;

        // Redeclare `buf` as slice of the received data and send reverse data back to origin.
        let buf = &mut buf[..amt];
        buf.reverse();
        socket.send_to(buf, &src)?;
    } // the socket is closed here
    Ok(())
}
```

## Trait implementations

```rust
impl Debug for UdpSocket
impl AsRawSocket for UdpSocket
impl FromRawSocket for UdpSocket
impl IntoRawSocket for UdpSocket
impl AsSocket for UdpSocket
impl From<UdpSocket> for OwnedSocket
impl From<OwnedSocket> for UdpSocket
impl AsFd for UdpSocket
impl From<UdpSocket> for OwnedFd
impl From<OwnedFd> for UdpSocket
impl AsRawFd for UdpSocket
impl FromRawFd for UdpSocket
impl IntoRawFd for UdpSocket
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L67).
