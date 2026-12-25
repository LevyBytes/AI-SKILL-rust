# `IpAddr`: `is_unspecified` and `unspecified_from`

## `is_unspecified`

```rust
#[must_use]
pub const fn is_unspecified(&self) -> bool
```

`impl IpAddr`. Stable since 1.12.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) for the special 'unspecified' address.

See the documentation for [`Ipv4Addr::is_unspecified()`](../ipv4-addr-struct/unspecified-and-is-unspecified.md#is_unspecified) and
[`Ipv6Addr::is_unspecified()`](../ipv6-addr-struct/unspecified-and-is-unspecified.md#is_unspecified) for more details.

### Examples

```rust
use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

assert_eq!(IpAddr::V4(Ipv4Addr::new(0, 0, 0, 0)).is_unspecified(), true);
assert_eq!(IpAddr::V6(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 0)).is_unspecified(), true);
```

## `unspecified_from`

```rust
#[must_use]
pub const fn unspecified_from(this: Self) -> Self
```

`impl IpAddr`. Nightly-only: `addr_unspecified_from`.

Returns the unspecified IP address for the same IP version.

Returns `0.0.0.0` for IPv4 and `::` for IPv6.

Use this method when you must bind a socket to an unspecified local
address that uses the same IP version as a remote address.

### Examples

```rust
#![feature(addr_unspecified_from)]
use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

let ipv4 = IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1));
assert_eq!(IpAddr::unspecified_from(ipv4), IpAddr::V4(Ipv4Addr::UNSPECIFIED));

let ipv6 = IpAddr::V6(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 1));
assert_eq!(IpAddr::unspecified_from(ipv6), IpAddr::V6(Ipv6Addr::UNSPECIFIED));
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L301).
