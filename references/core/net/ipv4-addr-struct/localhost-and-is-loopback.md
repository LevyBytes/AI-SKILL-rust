# `Ipv4Addr`: `LOCALHOST` and `is_loopback`

## `LOCALHOST`

```rust
pub const LOCALHOST: Self
```

`impl Ipv4Addr`. Stable since 1.30.0.

An IPv4 address with the address pointing to localhost: `127.0.0.1`

### Examples

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::LOCALHOST;
assert_eq!(addr, Ipv4Addr::new(127, 0, 0, 1));
```

## `is_loopback`

```rust
#[must_use]
pub const fn is_loopback(&self) -> bool
```

`impl Ipv4Addr`. Stable since 1.7.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is a loopback address (`127.0.0.0/8`).

This property is defined by [IETF RFC 1122](https://tools.ietf.org/html/rfc1122).

### Examples

```rust
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(127, 0, 0, 1).is_loopback(), true);
assert_eq!(Ipv4Addr::new(45, 22, 13, 197).is_loopback(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L652).
