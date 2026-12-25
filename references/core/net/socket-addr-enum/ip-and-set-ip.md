# `SocketAddr`: `ip` and `set_ip`

## `ip`

```rust
#[must_use]
pub const fn ip(&self) -> IpAddr
```

`impl SocketAddr`. Stable since 1.7.0; const since 1.69.0.

Returns the IP address associated with this socket address.

### Examples

```rust
use std::net::{IpAddr, Ipv4Addr, SocketAddr};

let socket = SocketAddr::new(IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)), 8080);
assert_eq!(socket.ip(), IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)));
```

## `set_ip`

```rust
pub const fn set_ip(&mut self, new_ip: IpAddr)
```

`impl SocketAddr`. Stable since 1.9.0; const since 1.87.0.

Changes the IP address associated with this socket address.

### Examples

```rust
use std::net::{IpAddr, Ipv4Addr, SocketAddr};

let mut socket = SocketAddr::new(IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)), 8080);
socket.set_ip(IpAddr::V4(Ipv4Addr::new(10, 10, 0, 1)));
assert_eq!(socket.ip(), IpAddr::V4(Ipv4Addr::new(10, 10, 0, 1)));
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L193).
