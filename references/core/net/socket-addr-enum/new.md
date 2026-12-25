# `SocketAddr`: `new`

```rust
#[must_use]
pub const fn new(ip: IpAddr, port: u16) -> SocketAddr
```

`impl SocketAddr`. Stable since 1.7.0; const since 1.69.0.

Creates a new socket address from an [IP address](../ip-addr-enum/ip-addr-enum.md) and a port number.

## Examples

```rust
use std::net::{IpAddr, Ipv4Addr, SocketAddr};

let socket = SocketAddr::new(IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)), 8080);
assert_eq!(socket.ip(), IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)));
assert_eq!(socket.port(), 8080);
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L172).
