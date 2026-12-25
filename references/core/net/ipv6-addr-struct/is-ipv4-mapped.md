# `Ipv6Addr`: `is_ipv4_mapped`

```rust
#[must_use]
pub const fn is_ipv4_mapped(&self) -> bool
```

`impl Ipv6Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if the address is an IPv4-mapped address (`::ffff:0:0/96`).

IPv4-mapped addresses can be converted to their canonical IPv4 address with
[`to_ipv4_mapped`](converting-to-ipv4.md#to_ipv4_mapped).

## Examples

```rust
#![feature(ip)]

use std::net::{Ipv4Addr, Ipv6Addr};

let ipv4_mapped = Ipv4Addr::new(192, 0, 2, 255).to_ipv6_mapped();
assert_eq!(ipv4_mapped.is_ipv4_mapped(), true);
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc000, 0x2ff).is_ipv4_mapped(), true);

assert_eq!(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 0).is_ipv4_mapped(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1996).
