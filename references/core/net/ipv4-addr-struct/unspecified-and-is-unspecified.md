# `Ipv4Addr`: `UNSPECIFIED` and `is_unspecified`

## `UNSPECIFIED`

```rust
pub const UNSPECIFIED: Self
```

`impl Ipv4Addr`. Stable since 1.30.0.

An IPv4 address representing an unspecified address: `0.0.0.0`

This corresponds to the constant `INADDR_ANY` in other languages.

### Examples

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::UNSPECIFIED;
assert_eq!(addr, Ipv4Addr::new(0, 0, 0, 0));
```

## `is_unspecified`

```rust
#[must_use]
pub const fn is_unspecified(&self) -> bool
```

`impl Ipv4Addr`. Stable since 1.12.0; const since 1.32.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) for the special 'unspecified' address (`0.0.0.0`).

This property is defined in _UNIX Network Programming, Second Edition_,
W. Richard Stevens, p. 891; see also [ip7](https://man7.org/linux/man-pages/man7/ip.7.html).

### Examples

```rust
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(0, 0, 0, 0).is_unspecified(), true);
assert_eq!(Ipv4Addr::new(45, 22, 13, 197).is_unspecified(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L668).
