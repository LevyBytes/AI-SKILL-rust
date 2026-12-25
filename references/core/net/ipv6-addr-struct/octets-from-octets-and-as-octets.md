# `Ipv6Addr`: `octets`, `from_octets` and `as_octets`

## `octets`

```rust
#[must_use]
pub const fn octets(&self) -> [u8; 16]
```

`impl Ipv6Addr`. Stable since 1.12.0; const since 1.32.0.

Returns the sixteen eight-bit integers the IPv6 address consists of.

```rust
use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0xff00, 0, 0, 0, 0, 0, 0, 0).octets(),
           [0xff, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
```

## `from_octets`

```rust
#[must_use]
pub const fn from_octets(octets: [u8; 16]) -> Ipv6Addr
```

`impl Ipv6Addr`. Stable since 1.91.0; const since 1.91.0.

Creates an `Ipv6Addr` from a sixteen element byte array.

### Examples

```rust
use std::net::Ipv6Addr;

let addr = Ipv6Addr::from_octets([
    0x19u8, 0x18u8, 0x17u8, 0x16u8, 0x15u8, 0x14u8, 0x13u8, 0x12u8,
    0x11u8, 0x10u8, 0x0fu8, 0x0eu8, 0x0du8, 0x0cu8, 0x0bu8, 0x0au8,
]);
assert_eq!(
    Ipv6Addr::new(
        0x1918, 0x1716, 0x1514, 0x1312,
        0x1110, 0x0f0e, 0x0d0c, 0x0b0a,
    ),
    addr
);
```

## `as_octets`

```rust
pub const fn as_octets(&self) -> &[u8; 16]
```

`impl Ipv6Addr`. Nightly-only: `ip_as_octets`.

Returns the sixteen eight-bit integers the IPv6 address consists of
as a slice.

### Examples

```rust
#![feature(ip_as_octets)]

use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0xff00, 0, 0, 0, 0, 0, 0, 0).as_octets(),
           &[255, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L2112).
