# `UdpSocket`: `local_addr` and `peer_addr`

## `peer_addr`

```rust
pub fn peer_addr(&self) -> Result<SocketAddr>
```

`impl UdpSocket`. Stable since 1.40.0.

Returns the socket address of the remote peer this socket was connected to.

### Examples

```rust,no_run
use std::net::{Ipv4Addr, SocketAddr, SocketAddrV4, UdpSocket};

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.connect("192.168.0.1:41203").expect("connect should succeed");
assert_eq!(socket.peer_addr().unwrap(),
           SocketAddr::V4(SocketAddrV4::new(Ipv4Addr::new(192, 168, 0, 1), 41203)));
```

If the socket isn't connected, it will return a [`NotConnected`](../../../core/io/error-kind-enum/error-kind-enum.md) error.

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
assert_eq!(socket.peer_addr().unwrap_err().kind(),
           std::io::ErrorKind::NotConnected);
```

## `local_addr`

```rust
pub fn local_addr(&self) -> Result<SocketAddr>
```

`impl UdpSocket`. Stable since 1.0.0.

Returns the socket address that this socket was created from.

### Examples

```rust,no_run
use std::net::{Ipv4Addr, SocketAddr, SocketAddrV4, UdpSocket};

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
assert_eq!(socket.local_addr().unwrap(),
           SocketAddr::V4(SocketAddrV4::new(Ipv4Addr::new(127, 0, 0, 1), 34254)));
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L241).
