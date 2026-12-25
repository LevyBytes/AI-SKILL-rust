# `IpAddr`: `is_global`

```rust
#[must_use]
pub const fn is_global(&self) -> bool
```

`impl IpAddr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if the address appears to be globally routable.

See the documentation for [`Ipv4Addr::is_global()`](../ipv4-addr-struct/is-global.md) and
[`Ipv6Addr::is_global()`](../ipv6-addr-struct/is-global.md) for more details.

## Examples

```rust
#![feature(ip)]

use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

assert_eq!(IpAddr::V4(Ipv4Addr::new(80, 9, 12, 3)).is_global(), true);
assert_eq!(IpAddr::V6(Ipv6Addr::new(0, 0, 0x1c9, 0, 0, 0xafc8, 0, 0x1)).is_global(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L379).
