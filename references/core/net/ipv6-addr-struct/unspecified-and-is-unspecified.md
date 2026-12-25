# `Ipv6Addr`: `UNSPECIFIED` and `is_unspecified`

## `UNSPECIFIED`

```rust
pub const UNSPECIFIED: Self
```

`impl Ipv6Addr`. Stable since 1.30.0.

An IPv6 address representing the unspecified address: `::`.

This corresponds to constant `IN6ADDR_ANY_INIT` or `in6addr_any` in other languages.

### Examples

```rust
use std::net::Ipv6Addr;

let addr = Ipv6Addr::UNSPECIFIED;
assert_eq!(addr, Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 0));
```

## `is_unspecified`

```rust
#[must_use]
pub const fn is_unspecified(&self) -> bool
```

`impl Ipv6Addr`. Stable since 1.7.0; const since 1.50.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) for the special 'unspecified' address (`::`).

This property is defined in [IETF RFC 4291](https://tools.ietf.org/html/rfc4291).

### Examples

```rust
use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).is_unspecified(), false);
assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 0).is_unspecified(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1509).
