# `Ipv6Addr`: `is_unicast` and `is_unicast_global`

## `is_unicast`

```rust
#[must_use]
pub const fn is_unicast(&self) -> bool
```

`impl Ipv6Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is a unicast address, as defined by [IETF RFC 4291](https://tools.ietf.org/html/rfc4291).
Any address that is not a [multicast address](is-multicast-and-multicast-scope.md#is_multicast) (`ff00::/8`) is unicast.

### Examples

```rust
#![feature(ip)]

use std::net::Ipv6Addr;

// The unspecified and loopback addresses are unicast.
assert_eq!(Ipv6Addr::UNSPECIFIED.is_unicast(), true);
assert_eq!(Ipv6Addr::LOCALHOST.is_unicast(), true);

// Any address that is not a multicast address (`ff00::/8`) is unicast.
assert_eq!(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 0).is_unicast(), true);
assert_eq!(Ipv6Addr::new(0xff00, 0, 0, 0, 0, 0, 0, 0).is_unicast(), false);
```

## `is_unicast_global`

```rust
#[must_use]
pub const fn is_unicast_global(&self) -> bool
```

`impl Ipv6Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if the address is a globally routable unicast address.

The following return false:

- the loopback address
- the link-local addresses
- unique local addresses
- the unspecified address
- the address range reserved for documentation

This method returns [`true`](../../primitive-types/bool-type/bool-type.md) for site-local addresses as per [RFC 4291 section 2.5.7](https://tools.ietf.org/html/rfc4291#section-2.5.7)

```no_rust
The special behavior of [the site-local unicast] prefix defined in [RFC3513] must no longer
be supported in new implementations (i.e., new implementations must treat this prefix as
Global Unicast).
```

### Examples

```rust
#![feature(ip)]

use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 0).is_unicast_global(), false);
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).is_unicast_global(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1764).
