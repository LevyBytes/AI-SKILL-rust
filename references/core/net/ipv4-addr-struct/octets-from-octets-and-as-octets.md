# `Ipv4Addr`: `octets`, `from_octets` and `as_octets`

## `octets`

```rust
#[must_use]
pub const fn octets(&self) -> [u8; 4]
```

`impl Ipv4Addr`. Stable since 1.0.0; const since 1.50.0.

Returns the four eight-bit integers that make up this address.

### Examples

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::new(127, 0, 0, 1);
assert_eq!(addr.octets(), [127, 0, 0, 1]);
```

## `from_octets`

```rust
#[must_use]
pub const fn from_octets(octets: [u8; 4]) -> Ipv4Addr
```

`impl Ipv4Addr`. Stable since 1.91.0; const since 1.91.0.

Creates an `Ipv4Addr` from a four element byte array.

### Examples

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::from_octets([13u8, 12u8, 11u8, 10u8]);
assert_eq!(Ipv4Addr::new(13, 12, 11, 10), addr);
```

## `as_octets`

```rust
pub const fn as_octets(&self) -> &[u8; 4]
```

`impl Ipv4Addr`. Nightly-only: `ip_as_octets`.

Returns the four eight-bit integers that make up this address
as a slice.

### Examples

```rust
#![feature(ip_as_octets)]

use std::net::Ipv4Addr;

let addr = Ipv4Addr::new(127, 0, 0, 1);
assert_eq!(addr.as_octets(), &[127, 0, 0, 1]);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L697).
