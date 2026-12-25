# `Ipv6Addr`: `is_global`

```rust
#[must_use]
pub const fn is_global(&self) -> bool
```

`impl Ipv6Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if the address appears to be globally reachable
as specified by the [IANA IPv6 Special-Purpose Address Registry](https://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.xhtml).

Whether or not an address is practically reachable will depend on your
network configuration. Most IPv6 addresses are globally reachable, unless
they are specifically defined as *not* globally reachable.

Non-exhaustive list of notable addresses that are not globally reachable:

- The [unspecified address](unspecified-and-is-unspecified.md#unspecified) ([`is_unspecified`](unspecified-and-is-unspecified.md#is_unspecified))
- The [loopback address](localhost-and-is-loopback.md#localhost) ([`is_loopback`](localhost-and-is-loopback.md#is_loopback))
- IPv4-mapped addresses
- Addresses reserved for benchmarking ([`is_benchmarking`](is-documentation-and-is-benchmarking.md#is_benchmarking))
- Addresses reserved for documentation ([`is_documentation`](is-documentation-and-is-benchmarking.md#is_documentation))
- Unique local addresses ([`is_unique_local`](is-unique-local.md))
- Unicast addresses with link-local scope ([`is_unicast_link_local`](is-unicast-link-local.md))

For the complete overview of which addresses are globally reachable, see the table at the [IANA IPv6 Special-Purpose Address Registry](https://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.xhtml).

Note that an address having global scope is not the same as being globally reachable,
and there is no direct relation between the two concepts: There exist addresses with global scope
that are not globally reachable (for example unique local addresses),
and addresses that are globally reachable without having global scope
(multicast addresses with non-global scope).

## Examples

```rust
#![feature(ip)]

use std::net::Ipv6Addr;

// Most IPv6 addresses are globally reachable:
assert_eq!(Ipv6Addr::new(0x26, 0, 0x1c9, 0, 0, 0xafc8, 0x10, 0x1).is_global(), true);

// However some addresses have been assigned a special meaning
// that makes them not globally reachable. Some examples are:

// The unspecified address (`::`)
assert_eq!(Ipv6Addr::UNSPECIFIED.is_global(), false);

// The loopback address (`::1`)
assert_eq!(Ipv6Addr::LOCALHOST.is_global(), false);

// IPv4-mapped addresses (`::ffff:0:0/96`)
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).is_global(), false);

// Addresses reserved for benchmarking (`2001:2::/48`)
assert_eq!(Ipv6Addr::new(0x2001, 2, 0, 0, 0, 0, 0, 1,).is_global(), false);

// Addresses reserved for documentation (`2001:db8::/32` and `3fff::/20`)
assert_eq!(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 1).is_global(), false);
assert_eq!(Ipv6Addr::new(0x3fff, 0, 0, 0, 0, 0, 0, 0).is_global(), false);

// Unique local addresses (`fc00::/7`)
assert_eq!(Ipv6Addr::new(0xfc02, 0, 0, 0, 0, 0, 0, 1).is_global(), false);

// Unicast addresses with link-local scope (`fe80::/10`)
assert_eq!(Ipv6Addr::new(0xfe81, 0, 0, 0, 0, 0, 0, 1).is_global(), false);

// For a complete overview see the IANA IPv6 Special-Purpose Address Registry.
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1684).
