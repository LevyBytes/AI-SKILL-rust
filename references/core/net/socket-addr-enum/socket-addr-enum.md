# `std::net::SocketAddr` enum

`std::net::SocketAddr`, also `core::net::SocketAddr`.

```rust
pub enum SocketAddr {
    V4(SocketAddrV4),
    V6(SocketAddrV6),
}
```

Stable since 1.0.0.

An internet socket address, either IPv4 or IPv6.

Internet socket addresses consist of an [IP address](../ip-addr-enum/ip-addr-enum.md), a 16-bit port number, as well
as possibly some version-dependent additional information. See [`SocketAddrV4`](../socket-addrv4-struct/socket-addrv4-struct.md)'s and
[`SocketAddrV6`](../socket-addrv6-struct/socket-addrv6-struct.md)'s respective documentation for more details.

## Portability

`SocketAddr` is intended to be a portable representation of socket addresses and is likely not
the same as the internal socket address type used by the target operating system's API. Like all
`repr(Rust)` structs, however, its exact layout remains undefined and should not be relied upon
between builds.

## Examples

```rust
use std::net::{IpAddr, Ipv4Addr, SocketAddr};

let socket = SocketAddr::new(IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)), 8080);

assert_eq!("127.0.0.1:8080".parse(), Ok(socket));
assert_eq!(socket.port(), 8080);
assert_eq!(socket.is_ipv4(), true);
```

## Variants

- **`V4`**: An IPv4 socket address.
- **`V6`**: An IPv6 socket address.

## Trait implementations

```rust
impl FromStr for SocketAddr
impl Copy for SocketAddr
impl Clone for SocketAddr
impl StructuralPartialEq for SocketAddr
impl PartialEq for SocketAddr
impl Eq for SocketAddr
impl Hash for SocketAddr
impl PartialOrd for SocketAddr
impl Ord for SocketAddr
impl From<SocketAddrV4> for SocketAddr
impl From<SocketAddrV6> for SocketAddr
impl<I: Into<IpAddr>> From<(I, u16)> for SocketAddr
impl Display for SocketAddr
impl Debug for SocketAddr
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L33).
