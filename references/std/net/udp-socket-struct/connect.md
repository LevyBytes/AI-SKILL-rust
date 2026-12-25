# `UdpSocket`: `connect`

```rust
pub fn connect<A: ToSocketAddrs>(&self, addr: A) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Connects this UDP socket to a remote address, allowing the `send` and
`recv` syscalls to be used to send data and also applies filters to only
receive data from the specified address.

If `addr` yields multiple addresses, `connect` will be attempted with
each of the addresses until the underlying OS function returns no
error. Note that usually, a successful `connect` call does not specify
that there is a remote server listening on the port, rather, such an
error would only be detected after the first send. If the OS returns an
error for each of the specified addresses, the error returned from the
last connection attempt (the last address) is returned.

## Examples

Creates a UDP socket bound to `127.0.0.1:3400` and connect the socket to
`127.0.0.1:8080`:

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:3400").expect("bind should succeed");
socket.connect("127.0.0.1:8080").expect("connect should succeed");
```

Unlike in the TCP case, passing an array of addresses to the `connect`
function of a UDP socket is not a useful thing to do: The OS will be
unable to determine whether something is listening on the remote
address without the application sending data.

If your first `connect` is to a loopback address, subsequent
`connect`s to non-loopback addresses might fail, depending
on the platform.

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L686).
