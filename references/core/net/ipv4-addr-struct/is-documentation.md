# `Ipv4Addr`: `is_documentation`

```rust
#[must_use]
pub const fn is_documentation(&self) -> bool
```

`impl Ipv4Addr`. Stable since 1.7.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this address is in a range designated for documentation.

This is defined in [IETF RFC 5737](https://tools.ietf.org/html/rfc5737):

- `192.0.2.0/24` (TEST-NET-1)
- `198.51.100.0/24` (TEST-NET-2)
- `203.0.113.0/24` (TEST-NET-3)

## Examples

```rust
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(192, 0, 2, 255).is_documentation(), true);
assert_eq!(Ipv4Addr::new(198, 51, 100, 65).is_documentation(), true);
assert_eq!(Ipv4Addr::new(203, 0, 113, 6).is_documentation(), true);
assert_eq!(Ipv4Addr::new(193, 34, 17, 19).is_documentation(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1089).
