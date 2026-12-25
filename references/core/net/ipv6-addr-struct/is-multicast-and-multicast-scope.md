# `Ipv6Addr`: `is_multicast` and `multicast_scope`

## `multicast_scope`

```rust
#[must_use]
pub const fn multicast_scope(&self) -> Option<Ipv6MulticastScope>
```

`impl Ipv6Addr`. Nightly-only: `ip`.

Returns the address's multicast scope if the address is multicast.

### Examples

```rust
#![feature(ip)]

use std::net::{Ipv6Addr, Ipv6MulticastScope};

assert_eq!(
    Ipv6Addr::new(0xff0e, 0, 0, 0, 0, 0, 0, 0).multicast_scope(),
    Some(Ipv6MulticastScope::Global)
);
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).multicast_scope(), None);
```

## `is_multicast`

```rust
#[must_use]
pub const fn is_multicast(&self) -> bool
```

`impl Ipv6Addr`. Stable since 1.7.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is a multicast address (`ff00::/8`).

This property is defined by [IETF RFC 4291](https://tools.ietf.org/html/rfc4291).

### Examples

```rust
use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0xff00, 0, 0, 0, 0, 0, 0, 0).is_multicast(), true);
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).is_multicast(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1928).
