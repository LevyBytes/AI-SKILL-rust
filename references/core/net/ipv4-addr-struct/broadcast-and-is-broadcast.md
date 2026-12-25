# `Ipv4Addr`: `BROADCAST` and `is_broadcast`

## `BROADCAST`

```rust
pub const BROADCAST: Self
```

`impl Ipv4Addr`. Stable since 1.30.0.

An IPv4 address representing the broadcast address: `255.255.255.255`.

### Examples

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::BROADCAST;
assert_eq!(addr, Ipv4Addr::new(255, 255, 255, 255));
```

## `is_broadcast`

```rust
#[must_use]
pub const fn is_broadcast(&self) -> bool
```

`impl Ipv4Addr`. Stable since 1.7.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is a broadcast address (`255.255.255.255`).

A broadcast address has all octets set to `255` as defined in [IETF RFC 919](https://tools.ietf.org/html/rfc919).

### Examples

```rust
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(255, 255, 255, 255).is_broadcast(), true);
assert_eq!(Ipv4Addr::new(236, 168, 10, 65).is_broadcast(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L681).
