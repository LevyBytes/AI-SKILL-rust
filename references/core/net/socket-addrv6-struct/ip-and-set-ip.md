# `SocketAddrV6`: `ip` and `set_ip`

## `ip`

```rust
#[must_use]
pub const fn ip(&self) -> &Ipv6Addr
```

`impl SocketAddrV6`. Stable since 1.0.0; const since 1.69.0.

Returns the IP address associated with this socket address.

### Examples

```rust
use std::net::{SocketAddrV6, Ipv6Addr};

let socket = SocketAddrV6::new(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1), 8080, 0, 0);
assert_eq!(socket.ip(), &Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1));
```

## `set_ip`

```rust
pub const fn set_ip(&mut self, new_ip: Ipv6Addr)
```

`impl SocketAddrV6`. Stable since 1.9.0; const since 1.87.0.

Changes the IP address associated with this socket address.

### Examples

```rust
use std::net::{SocketAddrV6, Ipv6Addr};

let mut socket = SocketAddrV6::new(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1), 8080, 0, 0);
socket.set_ip(Ipv6Addr::new(76, 45, 0, 0, 0, 0, 0, 0));
assert_eq!(socket.ip(), &Ipv6Addr::new(76, 45, 0, 0, 0, 0, 0, 0));
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L492).
