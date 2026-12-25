# `Ipv4Addr`: `is_multicast`

```rust
#[must_use]
pub const fn is_multicast(&self) -> bool
```

`impl Ipv4Addr`. Stable since 1.7.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is a multicast address (`224.0.0.0/4`).

Multicast addresses have a most significant octet between `224` and `239`,
and is defined by [IETF RFC 5771](https://tools.ietf.org/html/rfc5771).

## Examples

```rust
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(224, 254, 0, 0).is_multicast(), true);
assert_eq!(Ipv4Addr::new(236, 168, 10, 65).is_multicast(), true);
assert_eq!(Ipv4Addr::new(172, 16, 10, 65).is_multicast(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1039).
