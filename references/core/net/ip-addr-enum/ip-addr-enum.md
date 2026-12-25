# `std::net::IpAddr` enum

`std::net::IpAddr`, also `core::net::IpAddr`.

```rust
pub enum IpAddr {
    V4(Ipv4Addr),
    V6(Ipv6Addr),
}
```

Stable since 1.7.0.

An IP address, either IPv4 or IPv6.

This enum can contain either an [`Ipv4Addr`](../ipv4-addr-struct/ipv4-addr-struct.md) or an [`Ipv6Addr`](../ipv6-addr-struct/ipv6-addr-struct.md), see their
respective documentation for more details.

## Examples

```rust
use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

let localhost_v4 = IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1));
let localhost_v6 = IpAddr::V6(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1));

assert_eq!("127.0.0.1".parse(), Ok(localhost_v4));
assert_eq!("::1".parse(), Ok(localhost_v6));

assert_eq!(localhost_v4.is_ipv6(), false);
assert_eq!(localhost_v4.is_ipv4(), true);
```

## Variants

- **`V4`**: An IPv4 address.
- **`V6`**: An IPv6 address.

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L30).
