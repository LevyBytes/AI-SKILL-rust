# `IpAddr`: `is_ipv4` and `is_ipv6`

## `is_ipv4`

```rust
#[must_use]
pub const fn is_ipv4(&self) -> bool
```

`impl IpAddr`. Stable since 1.16.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this address is an [`IPv4` address](ip-addr-enum.md), and [`false`](../../primitive-types/bool-type/bool-type.md)
otherwise.

### Examples

```rust
use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

assert_eq!(IpAddr::V4(Ipv4Addr::new(203, 0, 113, 6)).is_ipv4(), true);
assert_eq!(IpAddr::V6(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 0)).is_ipv4(), false);
```

## `is_ipv6`

```rust
#[must_use]
pub const fn is_ipv6(&self) -> bool
```

`impl IpAddr`. Stable since 1.16.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this address is an [`IPv6` address](ip-addr-enum.md), and [`false`](../../primitive-types/bool-type/bool-type.md)
otherwise.

### Examples

```rust
use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

assert_eq!(IpAddr::V4(Ipv4Addr::new(203, 0, 113, 6)).is_ipv6(), false);
assert_eq!(IpAddr::V6(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 0)).is_ipv6(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L480).
