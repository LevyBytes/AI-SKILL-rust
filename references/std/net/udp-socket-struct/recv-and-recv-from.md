# `UdpSocket`: `recv` and `recv_from`

## `recv_from`

```rust
pub fn recv_from(&self, buf: &mut [u8]) -> Result<(usize, SocketAddr)>
```

`impl UdpSocket`. Stable since 1.0.0.

Receives a single datagram message on the socket. On success, returns the number
of bytes read and the origin.

[`buf` must hold the whole message; excess bytes may be discarded](peek-and-peek-from.md#peek_from).

Refer to the platform-specific documentation on this function; it is considered
correct for its behavior to differ from [`UdpSocket::recv`](#recv) if the underlying system
call does so.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
let mut buf = [0; 10];
let (number_of_bytes, src_addr) = socket.recv_from(&mut buf)
                                        .expect("recv_from should succeed");
let filled_buf = &mut buf[..number_of_bytes];
```

## `recv`

```rust
pub fn recv(&self, buf: &mut [u8]) -> Result<usize>
```

`impl UdpSocket`. Stable since 1.9.0.

Receives a single datagram message on the socket from the remote address to
which it is connected. On success, returns the number of bytes read.

[`buf` must hold the whole message; excess bytes may be discarded](peek-and-peek-from.md#peek_from).

[`UdpSocket::connect`](connect.md) will connect this socket to a remote address. This
method will fail if the socket is not connected.

Refer to the platform-specific documentation on this function; it is considered
correct for its behavior to differ from [`UdpSocket::recv_from`](#recv_from) if the underlying
system call does so.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.connect("127.0.0.1:8080").expect("connect should succeed");
let mut buf = [0; 10];
match socket.recv(&mut buf) {
    Ok(received) => println!("received {received} bytes {:?}", &buf[..received]),
    Err(e) => println!("recv function failed: {e:?}"),
}
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L149).
