# `UdpSocket`: `peek` and `peek_from`

## `peek_from`

```rust
pub fn peek_from(&self, buf: &mut [u8]) -> Result<(usize, SocketAddr)>
```

`impl UdpSocket`. Stable since 1.18.0.

Receives a single datagram message on the socket, without removing it from the
queue. On success, returns the number of bytes read and the origin.

The function must be called with valid byte array `buf` of sufficient size to
hold the message bytes. If a message is too long to fit in the supplied buffer,
excess bytes may be discarded.

Successive calls return the same data. This is accomplished by passing
`MSG_PEEK` as a flag to the underlying `recvfrom` system call.

Do not use this function to implement busy waiting, instead use `libc::poll` to
synchronize IO events on one or more sockets.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
let mut buf = [0; 10];
let (number_of_bytes, src_addr) = socket.peek_from(&mut buf)
                                        .expect("recv_from should succeed");
let filled_buf = &mut buf[..number_of_bytes];
```

## `peek`

```rust
pub fn peek(&self, buf: &mut [u8]) -> Result<usize>
```

`impl UdpSocket`. Stable since 1.18.0.

Receives single datagram on the socket from the remote address to which it is
connected, without removing the message from input queue. On success, returns
the number of bytes peeked.

The function must be called with valid byte array `buf` of sufficient size to
hold the message bytes. If a message is too long to fit in the supplied buffer,
excess bytes may be discarded.

Successive calls return the same data. This is accomplished by passing
`MSG_PEEK` as a flag to the underlying `recv` system call.

Do not use this function to implement busy waiting, instead use `libc::poll` to
synchronize IO events on one or more sockets.

[`UdpSocket::connect`](connect.md) will connect this socket to a remote address. This
method will fail if the socket is not connected.

### Errors

This method will fail if the socket is not connected. The `connect` method
will connect this socket to a remote address.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.connect("127.0.0.1:8080").expect("connect should succeed");
let mut buf = [0; 10];
match socket.peek(&mut buf) {
    Ok(received) => println!("received {received} bytes"),
    Err(e) => println!("peek function failed: {e:?}"),
}
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L178).
