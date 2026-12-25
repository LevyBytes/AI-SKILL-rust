# `std::net::Ipv4Addr` struct

`std::net::Ipv4Addr`, also `core::net::Ipv4Addr`.

```rust
pub struct Ipv4Addr { /* private fields */ }
```

Stable since 1.0.0.

An IPv4 address.

IPv4 addresses are defined as 32-bit integers in [IETF RFC 791](https://tools.ietf.org/html/rfc791).
They are usually represented as four octets.

See [`IpAddr`](../ip-addr-enum/ip-addr-enum.md) for a type encompassing both IPv4 and IPv6 addresses.

## Textual representation

`Ipv4Addr` provides a [`FromStr`](../../str/from-str-trait.md) implementation. The four octets are in decimal
notation, divided by `.` (this is called "dot-decimal notation").
Notably, octal numbers (which are indicated with a leading `0`) and hexadecimal numbers (which
are indicated with a leading `0x`) are not allowed per [IETF RFC 6943](https://tools.ietf.org/html/rfc6943#section-3.1.1).

## Examples

```rust
use std::net::Ipv4Addr;

let localhost = Ipv4Addr::new(127, 0, 0, 1);
assert_eq!("127.0.0.1".parse(), Ok(localhost));
assert_eq!(localhost.is_loopback(), true);
assert!("012.004.002.000".parse::<Ipv4Addr>().is_err()); // all octets are in octal
assert!("0000000.0.0.0".parse::<Ipv4Addr>().is_err()); // first octet is a zero in octal
assert!("0xcb.0x0.0x71.0x00".parse::<Ipv4Addr>().is_err()); // all octets are in hex
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L74).
