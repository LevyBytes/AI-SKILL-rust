# `std::net::SocketAddrV4` struct

`std::net::SocketAddrV4`, also `core::net::SocketAddrV4`.

```rust
pub struct SocketAddrV4 { /* private fields */ }
```

Stable since 1.0.0.

An IPv4 socket address.

IPv4 socket addresses consist of an [`IPv4` address](../ipv4-addr-struct/ipv4-addr-struct.md) and a 16-bit port number, as
stated in [IETF RFC 793](https://tools.ietf.org/html/rfc793).

See [`SocketAddr`](../socket-addr-enum/socket-addr-enum.md) for a type encompassing both IPv4 and IPv6 socket addresses.

## Portability

`SocketAddrV4` is intended to be a portable representation of socket addresses and is likely not
the same as the internal socket address type used by the target operating system's API. Like all
`repr(Rust)` structs, however, its exact layout remains undefined and should not be relied upon
between builds.

## Textual representation

`SocketAddrV4` provides a [`FromStr`](../../str/from-str-trait.md) implementation.
It accepts an IPv4 address in its [textual representation](../ipv4-addr-struct/ipv4-addr-struct.md#textual-representation), followed by a
single `:`, followed by the port encoded as a decimal integer.  Other
formats are not accepted.

## Examples

```rust
use std::net::{Ipv4Addr, SocketAddrV4};

let socket = SocketAddrV4::new(Ipv4Addr::new(127, 0, 0, 1), 8080);

assert_eq!("127.0.0.1:8080".parse(), Ok(socket));
assert_eq!(socket.ip(), &Ipv4Addr::new(127, 0, 0, 1));
assert_eq!(socket.port(), 8080);
```

## Trait implementations

```rust
impl FromStr for SocketAddrV4
impl Copy for SocketAddrV4
impl Clone for SocketAddrV4
impl Eq for SocketAddrV4
impl StructuralPartialEq for SocketAddrV4
impl PartialEq for SocketAddrV4
impl Ord for SocketAddrV4
impl PartialOrd for SocketAddrV4
impl Hash for SocketAddrV4
impl From<SocketAddrV4> for SocketAddr
impl Display for SocketAddrV4
impl Debug for SocketAddrV4
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L81).
