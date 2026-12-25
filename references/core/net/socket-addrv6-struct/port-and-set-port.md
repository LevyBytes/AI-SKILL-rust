# `SocketAddrV6`: `port` and `set_port`

## `port`

```rust
#[must_use]
pub const fn port(&self) -> u16
```

`impl SocketAddrV6`. Stable since 1.0.0; const since 1.69.0.

Returns the port number associated with this socket address.

### Examples

```rust
use std::net::{SocketAddrV6, Ipv6Addr};

let socket = SocketAddrV6::new(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1), 8080, 0, 0);
assert_eq!(socket.port(), 8080);
```

## `set_port`

```rust
pub const fn set_port(&mut self, new_port: u16)
```

`impl SocketAddrV6`. Stable since 1.9.0; const since 1.87.0.

Changes the port number associated with this socket address.

### Examples

```rust
use std::net::{SocketAddrV6, Ipv6Addr};

let mut socket = SocketAddrV6::new(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1), 8080, 0, 0);
socket.set_port(4242);
assert_eq!(socket.port(), 4242);
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L528).
