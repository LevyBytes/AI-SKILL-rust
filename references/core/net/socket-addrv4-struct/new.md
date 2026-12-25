# `SocketAddrV4`: `new`

```rust
#[must_use]
pub const fn new(ip: Ipv4Addr, port: u16) -> SocketAddrV4
```

`impl SocketAddrV4`. Stable since 1.0.0; const since 1.69.0.

Creates a new socket address from an [`IPv4` address](../ipv4-addr-struct/ipv4-addr-struct.md) and a port number.

## Examples

```rust
use std::net::{SocketAddrV4, Ipv4Addr};

let socket = SocketAddrV4::new(Ipv4Addr::new(127, 0, 0, 1), 8080);
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L376).
