# `Ipv6Addr`: `LOCALHOST` and `is_loopback`

## `LOCALHOST`

```rust
pub const LOCALHOST: Self
```

`impl Ipv6Addr`. Stable since 1.30.0.

An IPv6 address representing localhost: `::1`.

This corresponds to constant `IN6ADDR_LOOPBACK_INIT` or `in6addr_loopback` in other
languages.

### Examples

```rust
use std::net::Ipv6Addr;

let addr = Ipv6Addr::LOCALHOST;
assert_eq!(addr, Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1));
```

## `is_loopback`

```rust
#[must_use]
pub const fn is_loopback(&self) -> bool
```

`impl Ipv6Addr`. Stable since 1.7.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is the [loopback address](#localhost) (`::1`),
as defined in [IETF RFC 4291 section 2.5.3](https://tools.ietf.org/html/rfc4291#section-2.5.3).

Contrary to IPv4, in IPv6 there is only one loopback address.

### Examples

```rust
use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).is_loopback(), false);
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 0x1).is_loopback(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1492).
