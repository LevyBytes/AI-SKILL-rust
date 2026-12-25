# `std::net::SocketAddrV6` struct

`std::net::SocketAddrV6`, also `core::net::SocketAddrV6`.

```rust
pub struct SocketAddrV6 { /* private fields */ }
```

Stable since 1.0.0.

An IPv6 socket address.

IPv6 socket addresses consist of an [`IPv6` address](../ipv6-addr-struct/ipv6-addr-struct.md), a 16-bit port number, as well
as fields containing the traffic class, the flow label, and a scope identifier
(see [IETF RFC 2553, Section 3.3](https://tools.ietf.org/html/rfc2553#section-3.3) for more details).

See [`SocketAddr`](../socket-addr-enum/socket-addr-enum.md) for a type encompassing both IPv4 and IPv6 socket addresses.

## Portability

`SocketAddrV6` is intended to be a portable representation of socket addresses and is likely not
the same as the internal socket address type used by the target operating system's API. Like all
`repr(Rust)` structs, however, its exact layout remains undefined and should not be relied upon
between builds.

## Textual representation

`SocketAddrV6` provides a [`FromStr`](../../str/from-str-trait.md) implementation,
based on the bracketed format recommended by [IETF RFC 5952](https://tools.ietf.org/html/rfc5952#section-6),
with scope identifiers based on those specified in [IETF RFC 4007](https://tools.ietf.org/html/rfc4007#section-11).

It accepts addresses consisting of the following elements, in order:

  - A left square bracket (`[`)
  - The [textual representation](../ipv6-addr-struct/ipv6-addr-struct.md#textual-representation) of an IPv6 address
  - _Optionally_, a percent sign (`%`) followed by the scope identifier
    encoded as a decimal integer
  - A right square bracket (`]`)
  - A colon (`:`)
  - The port, encoded as a decimal integer.

For example, the string `[2001:db8::413]:443` represents a `SocketAddrV6`
with the address `2001:db8::413` and port `443`.  The string
`[2001:db8::413%612]:443` represents the same address and port, with a
scope identifier of `612`.

Other formats are not accepted.

## Examples

```rust
use std::net::{Ipv6Addr, SocketAddrV6};

let socket = SocketAddrV6::new(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 1), 8080, 0, 0);

assert_eq!("[2001:db8::1]:8080".parse(), Ok(socket));
assert_eq!(socket.ip(), &Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 1));
assert_eq!(socket.port(), 8080);

let mut with_scope = socket.clone();
with_scope.set_scope_id(3);
assert_eq!("[2001:db8::1%3]:8080".parse(), Ok(with_scope));
```

## Trait implementations

```rust
impl FromStr for SocketAddrV6
impl Copy for SocketAddrV6
impl Clone for SocketAddrV6
impl Eq for SocketAddrV6
impl StructuralPartialEq for SocketAddrV6
impl PartialEq for SocketAddrV6
impl Ord for SocketAddrV6
impl PartialOrd for SocketAddrV6
impl Hash for SocketAddrV6
impl From<SocketAddrV6> for SocketAddr
impl Display for SocketAddrV6
impl Debug for SocketAddrV6
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L147).
