# `Ipv6Addr`: `is_unique_local`

```rust
#[must_use]
pub const fn is_unique_local(&self) -> bool
```

`impl Ipv6Addr`. Stable since 1.84.0; const since 1.84.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is a unique local address (`fc00::/7`).

This property is defined in [IETF RFC 4193](https://tools.ietf.org/html/rfc4193).

## Examples

```rust
use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).is_unique_local(), false);
assert_eq!(Ipv6Addr::new(0xfc02, 0, 0, 0, 0, 0, 0, 0).is_unique_local(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1736).
