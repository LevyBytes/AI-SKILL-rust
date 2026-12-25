# `Ipv4Addr`: `is_link_local`

```rust
#[must_use]
pub const fn is_link_local(&self) -> bool
```

`impl Ipv4Addr`. Stable since 1.7.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if the address is link-local (`169.254.0.0/16`).

This property is defined by [IETF RFC 3927](https://tools.ietf.org/html/rfc3927).

## Examples

```rust
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(169, 254, 0, 0).is_link_local(), true);
assert_eq!(Ipv4Addr::new(169, 254, 10, 65).is_link_local(), true);
assert_eq!(Ipv4Addr::new(16, 89, 10, 65).is_link_local(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L838).
