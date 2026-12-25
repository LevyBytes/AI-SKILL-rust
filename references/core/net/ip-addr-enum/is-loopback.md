# `IpAddr`: `is_loopback`

```rust
#[must_use]
pub const fn is_loopback(&self) -> bool
```

`impl IpAddr`. Stable since 1.12.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is a loopback address.

See the documentation for [`Ipv4Addr::is_loopback()`](../ipv4-addr-struct/localhost-and-is-loopback.md#is_loopback) and
[`Ipv6Addr::is_loopback()`](../ipv6-addr-struct/localhost-and-is-loopback.md#is_loopback) for more details.

## Examples

```rust
use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

assert_eq!(IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)).is_loopback(), true);
assert_eq!(IpAddr::V6(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 0x1)).is_loopback(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L354).
