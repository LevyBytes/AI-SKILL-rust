# `core::net` module and `AddrParseError`

## `net` module

Module `core::net`. Stable since 1.77.0.

Networking primitives for IP communication.

This module provides types for IP and socket addresses.

### Organization

* [`IpAddr`](ip-addr-enum/ip-addr-enum.md) represents IP addresses of either IPv4 or IPv6; [`Ipv4Addr`](ipv4-addr-struct/ipv4-addr-struct.md) and
  [`Ipv6Addr`](ipv6-addr-struct/ipv6-addr-struct.md) are respectively IPv4 and IPv6 addresses
* [`SocketAddr`](socket-addr-enum/socket-addr-enum.md) represents socket addresses of either IPv4 or IPv6; [`SocketAddrV4`](socket-addrv4-struct/socket-addrv4-struct.md)
  and [`SocketAddrV6`](socket-addrv6-struct/socket-addrv6-struct.md) are respectively IPv4 and IPv6 socket addresses

## `AddrParseError` struct

```rust
pub struct AddrParseError(/* private fields */);
```

`std::net::AddrParseError`, also `core::net::AddrParseError`. Stable since 1.0.0.

An error which can be returned when parsing an IP address or a socket address.

This error is used as the error type for the [`FromStr`](../str/from-str-trait.md) implementation for
[`IpAddr`](ip-addr-enum/ip-addr-enum.md), [`Ipv4Addr`](ipv4-addr-struct/ipv4-addr-struct.md), [`Ipv6Addr`](ipv6-addr-struct/ipv6-addr-struct.md), [`SocketAddr`](socket-addr-enum/socket-addr-enum.md), [`SocketAddrV4`](socket-addrv4-struct/socket-addrv4-struct.md), and
[`SocketAddrV6`](socket-addrv6-struct/socket-addrv6-struct.md).

### Potential causes

`AddrParseError` may be thrown because the provided string does not parse as the given type,
often because it includes information only handled by a different address type.

```rust,should_panic
use std::net::IpAddr;
let _foo: IpAddr = "127.0.0.1:8080".parse().expect("Cannot handle the socket port");
```

[`IpAddr`](ip-addr-enum/ip-addr-enum.md) doesn't handle the port. Use [`SocketAddr`](socket-addr-enum/socket-addr-enum.md) instead.

```rust
use std::net::SocketAddr;

// No problem, the `panic!` message has disappeared.
let _foo: SocketAddr = "127.0.0.1:8080".parse().expect("`parse` should succeed");
```

### Trait implementations

```rust
impl Debug for AddrParseError
impl Clone for AddrParseError
impl StructuralPartialEq for AddrParseError
impl PartialEq for AddrParseError
impl Eq for AddrParseError
impl Display for AddrParseError
impl Error for AddrParseError
```

Source: [`net`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/mod.rs), [`parser.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/parser.rs).
