# `UdpSocket`: `send` and `send_to`

## `send_to`

```rust
pub fn send_to<A: ToSocketAddrs>(&self, buf: &[u8], addr: A) -> Result<usize>
```

`impl UdpSocket`. Stable since 1.0.0.

Sends data on the socket to the given address. On success, returns the
number of bytes written. Note that the operating system may refuse
buffers larger than 65507. However, partial writes are not possible
until buffer sizes above `i32::MAX`.

Address type can be any implementor of [`ToSocketAddrs`](../to-socket-addrs-trait/to-socket-addrs-trait.md) trait. See its
documentation for concrete examples.

It is possible for `addr` to yield multiple addresses, but `send_to`
will only send data to the first address yielded by `addr`.

This will return an error when the IP version of the local socket
does not match that returned from [`ToSocketAddrs`](../to-socket-addrs-trait/to-socket-addrs-trait.md).

See [Issue #34202](https://github.com/rust-lang/rust/issues/34202) for more details.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.send_to(&[0; 10], "127.0.0.1:4242").expect("send_to should succeed");
```

## `send`

```rust
pub fn send(&self, buf: &[u8]) -> Result<usize>
```

`impl UdpSocket`. Stable since 1.9.0.

Sends data on the socket to the remote address to which it is connected.
On success, returns the number of bytes written. Note that the operating
system may refuse buffers larger than 65507. However, partial writes are
not possible until buffer sizes above `i32::MAX`.

[`UdpSocket::connect`](connect.md) will connect this socket to a remote address. This
method will fail if the socket is not connected.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.connect("127.0.0.1:8080").expect("connect should succeed");
socket.send(&[0, 1, 2]).expect("send should succeed");
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L209).
