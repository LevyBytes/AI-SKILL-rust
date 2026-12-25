# `Ipv4Addr`: `is_private`

```rust
#[must_use]
pub const fn is_private(&self) -> bool
```

`impl Ipv4Addr`. Stable since 1.7.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is a private address.

The private address ranges are defined in [IETF RFC 1918](https://tools.ietf.org/html/rfc1918) and include:

 - `10.0.0.0/8`
 - `172.16.0.0/12`
 - `192.168.0.0/16`

## Examples

```rust
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(10, 0, 0, 1).is_private(), true);
assert_eq!(Ipv4Addr::new(10, 10, 10, 10).is_private(), true);
assert_eq!(Ipv4Addr::new(172, 16, 10, 10).is_private(), true);
assert_eq!(Ipv4Addr::new(172, 29, 45, 14).is_private(), true);
assert_eq!(Ipv4Addr::new(172, 32, 0, 2).is_private(), false);
assert_eq!(Ipv4Addr::new(192, 168, 0, 2).is_private(), true);
assert_eq!(Ipv4Addr::new(192, 169, 0, 2).is_private(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L810).
