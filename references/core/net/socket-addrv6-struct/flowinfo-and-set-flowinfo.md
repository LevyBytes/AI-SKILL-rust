# `SocketAddrV6`: `flowinfo` and `set_flowinfo`

## `flowinfo`

```rust
#[must_use]
pub const fn flowinfo(&self) -> u32
```

`impl SocketAddrV6`. Stable since 1.0.0; const since 1.69.0.

Returns the flow information associated with this address.

This information corresponds to the `sin6_flowinfo` field in C's `netinet/in.h`,
as specified in [IETF RFC 2553, Section 3.3](https://tools.ietf.org/html/rfc2553#section-3.3).
It combines information about the flow label and the traffic class as specified
in [IETF RFC 2460](https://tools.ietf.org/html/rfc2460), respectively [Section 6](https://tools.ietf.org/html/rfc2460#section-6) and [Section 7](https://tools.ietf.org/html/rfc2460#section-7).

### Examples

```rust
use std::net::{SocketAddrV6, Ipv6Addr};

let socket = SocketAddrV6::new(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1), 8080, 10, 0);
assert_eq!(socket.flowinfo(), 10);
```

## `set_flowinfo`

```rust
pub const fn set_flowinfo(&mut self, new_flowinfo: u32)
```

`impl SocketAddrV6`. Stable since 1.9.0; const since 1.87.0.

Changes the flow information associated with this socket address.

See [`SocketAddrV6::flowinfo`](#flowinfo)'s documentation for more details.

### Examples

```rust
use std::net::{SocketAddrV6, Ipv6Addr};

let mut socket = SocketAddrV6::new(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1), 8080, 10, 0);
socket.set_flowinfo(56);
assert_eq!(socket.flowinfo(), 56);
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L574).
