# `Ipv4Addr`: `is_shared`

```rust
#[must_use]
pub const fn is_shared(&self) -> bool
```

`impl Ipv4Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this address is part of the Shared Address Space defined in
[IETF RFC 6598](https://tools.ietf.org/html/rfc6598) (`100.64.0.0/10`).

## Examples

```rust
#![feature(ip)]
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(100, 64, 0, 0).is_shared(), true);
assert_eq!(Ipv4Addr::new(100, 127, 255, 255).is_shared(), true);
assert_eq!(Ipv4Addr::new(100, 128, 0, 0).is_shared(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L952).
