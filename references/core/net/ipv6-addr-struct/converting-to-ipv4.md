# `Ipv6Addr`: `to_ipv4`, `to_ipv4_mapped` and `to_canonical`

## `to_ipv4_mapped`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_ipv4_mapped(&self) -> Option<Ipv4Addr>
```

`impl Ipv6Addr`. Stable since 1.63.0; const since 1.75.0.

Converts this address to an [`IPv4` address](../ipv4-addr-struct/ipv4-addr-struct.md) if it's an [IPv4-mapped](ipv6-addr-struct.md) address,
as defined in [IETF RFC 4291 section 2.5.5.2](https://tools.ietf.org/html/rfc4291#section-2.5.5.2), otherwise returns [`None`](../../option/option-enum/option-enum.md).

`::ffff:a.b.c.d` becomes `a.b.c.d`.
All addresses *not* starting with `::ffff` will return `None`.

### Examples

```rust
use std::net::{Ipv4Addr, Ipv6Addr};

assert_eq!(Ipv6Addr::new(0xff00, 0, 0, 0, 0, 0, 0, 0).to_ipv4_mapped(), None);
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).to_ipv4_mapped(),
           Some(Ipv4Addr::new(192, 10, 2, 255)));
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1).to_ipv4_mapped(), None);
```

## `to_ipv4`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_ipv4(&self) -> Option<Ipv4Addr>
```

`impl Ipv6Addr`. Stable since 1.0.0; const since 1.50.0.

Converts this address to an [`IPv4` address](../ipv4-addr-struct/ipv4-addr-struct.md) if it is either
an [IPv4-compatible](ipv6-addr-struct.md#ipv4-compatible-ipv6-addresses) address as defined in [IETF RFC 4291 section 2.5.5.1](https://tools.ietf.org/html/rfc4291#section-2.5.5.1),
or an [IPv4-mapped](ipv6-addr-struct.md#ipv4-mapped-ipv6-addresses) address as defined in [IETF RFC 4291 section 2.5.5.2](https://tools.ietf.org/html/rfc4291#section-2.5.5.2),
otherwise returns [`None`](../../option/option-enum/option-enum.md).

Note that this will return an [`IPv4` address](../ipv4-addr-struct/ipv4-addr-struct.md) for the IPv6 loopback address `::1`. Use
[`Ipv6Addr::to_ipv4_mapped`](#to_ipv4_mapped) to avoid this.

`::a.b.c.d` and `::ffff:a.b.c.d` become `a.b.c.d`. `::1` becomes `0.0.0.1`.
All addresses *not* starting with either all zeroes or `::ffff` will return `None`.

### Examples

```rust
use std::net::{Ipv4Addr, Ipv6Addr};

assert_eq!(Ipv6Addr::new(0xff00, 0, 0, 0, 0, 0, 0, 0).to_ipv4(), None);
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).to_ipv4(),
           Some(Ipv4Addr::new(192, 10, 2, 255)));
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1).to_ipv4(),
           Some(Ipv4Addr::new(0, 0, 0, 1)));
```

## `to_canonical`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_canonical(&self) -> IpAddr
```

`impl Ipv6Addr`. Stable since 1.75.0; const since 1.75.0.

Converts this address to an `IpAddr::V4` if it is an IPv4-mapped address,
otherwise returns self wrapped in an `IpAddr::V6`.

### Examples

```rust
use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0x7f00, 0x1).is_loopback(), false);
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0x7f00, 0x1).to_canonical().is_loopback(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L2025).
