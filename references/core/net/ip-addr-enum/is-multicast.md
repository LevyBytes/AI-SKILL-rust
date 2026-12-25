# `IpAddr`: `is_multicast`

```rust
#[must_use]
pub const fn is_multicast(&self) -> bool
```

`impl IpAddr`. Stable since 1.12.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is a multicast address.

See the documentation for [`Ipv4Addr::is_multicast()`](../ipv4-addr-struct/is-multicast.md) and
[`Ipv6Addr::is_multicast()`](../ipv6-addr-struct/is-multicast-and-multicast-scope.md#is_multicast) for more details.

## Examples

```rust
use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

assert_eq!(IpAddr::V4(Ipv4Addr::new(224, 254, 0, 0)).is_multicast(), true);
assert_eq!(IpAddr::V6(Ipv6Addr::new(0xff00, 0, 0, 0, 0, 0, 0, 0)).is_multicast(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L403).
