# `Ipv4Addr`: `to_ipv6_compatible` and `to_ipv6_mapped`

## `to_ipv6_compatible`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_ipv6_compatible(&self) -> Ipv6Addr
```

`impl Ipv4Addr`. Stable since 1.0.0; const since 1.50.0.

Converts this address to an [IPv4-compatible](../ipv6-addr-struct/ipv6-addr-struct.md#ipv4-compatible-ipv6-addresses) [`IPv6` address](../ipv6-addr-struct/ipv6-addr-struct.md).

`a.b.c.d` becomes `::a.b.c.d`

Note that IPv4-compatible addresses have been officially deprecated.
If you don't explicitly need an IPv4-compatible address for legacy reasons, consider using `to_ipv6_mapped` instead.

### Examples

```rust
use std::net::{Ipv4Addr, Ipv6Addr};

assert_eq!(
    Ipv4Addr::new(192, 0, 2, 255).to_ipv6_compatible(),
    Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0xc000, 0x2ff)
);
```

## `to_ipv6_mapped`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_ipv6_mapped(&self) -> Ipv6Addr
```

`impl Ipv4Addr`. Stable since 1.0.0; const since 1.50.0.

Converts this address to an [IPv4-mapped](../ipv6-addr-struct/ipv6-addr-struct.md#ipv4-mapped-ipv6-addresses) [`IPv6` address](../ipv6-addr-struct/ipv6-addr-struct.md).

`a.b.c.d` becomes `::ffff:a.b.c.d`

### Examples

```rust
use std::net::{Ipv4Addr, Ipv6Addr};

assert_eq!(Ipv4Addr::new(192, 0, 2, 255).to_ipv6_mapped(),
           Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc000, 0x2ff));
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1118).
