# `Ipv4Addr`: `is_reserved`

```rust
#[must_use]
pub const fn is_reserved(&self) -> bool
```

`impl Ipv4Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this address is reserved by IANA for future use.

[IETF RFC 1112](https://tools.ietf.org/html/rfc1112) defines the block of reserved addresses as `240.0.0.0/4`.
This range normally includes the broadcast address `255.255.255.255`, but
this implementation explicitly excludes it, since it is obviously not
reserved for future use.

## Warning

As IANA assigns new addresses, this method will be
updated. This may result in non-reserved addresses being
treated as reserved in code that relies on an outdated version
of this method.

## Examples

```rust
#![feature(ip)]
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(240, 0, 0, 0).is_reserved(), true);
assert_eq!(Ipv4Addr::new(255, 255, 255, 254).is_reserved(), true);

assert_eq!(Ipv4Addr::new(239, 255, 255, 255).is_reserved(), false);
// The broadcast address is not considered as reserved for future use by this implementation
assert_eq!(Ipv4Addr::new(255, 255, 255, 255).is_reserved(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1015).
