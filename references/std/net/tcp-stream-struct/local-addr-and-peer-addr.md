# `TcpStream`: `local_addr` and `peer_addr`

## `peer_addr`

```rust
pub fn peer_addr(&self) -> Result<SocketAddr>
```

`impl TcpStream`. Stable since 1.0.0.

Returns the socket address of the remote peer of this TCP connection.

### Examples

```rust,no_run
use std::net::{Ipv4Addr, SocketAddr, SocketAddrV4, TcpStream};

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
assert_eq!(stream.peer_addr().unwrap(),
           SocketAddr::V4(SocketAddrV4::new(Ipv4Addr::new(127, 0, 0, 1), 8080)));
```

## `local_addr`

```rust
pub fn local_addr(&self) -> Result<SocketAddr>
```

`impl TcpStream`. Stable since 1.0.0.

Returns the socket address of the local half of this TCP connection.

### Examples

```rust,no_run
use std::net::{IpAddr, Ipv4Addr, TcpStream};

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
assert_eq!(stream.local_addr().unwrap().ip(),
           IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)));
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L202).
