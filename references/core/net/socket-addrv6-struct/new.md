# `SocketAddrV6`: `new`

```rust
#[must_use]
pub const fn new(ip: Ipv6Addr, port: u16, flowinfo: u32, scope_id: u32) -> SocketAddrV6
```

`impl SocketAddrV6`. Stable since 1.0.0; const since 1.69.0.

Creates a new socket address from an [`IPv6` address](../ipv6-addr-struct/ipv6-addr-struct.md), a 16-bit port number,
and the `flowinfo` and `scope_id` fields.

For more information on the meaning and layout of the `flowinfo` and `scope_id`
parameters, see [IETF RFC 2553, Section 3.3](https://tools.ietf.org/html/rfc2553#section-3.3).

## Examples

```rust
use std::net::{SocketAddrV6, Ipv6Addr};

let socket = SocketAddrV6::new(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1), 8080, 0, 0);
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L474).
