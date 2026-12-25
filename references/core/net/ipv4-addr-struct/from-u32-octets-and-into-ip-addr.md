# `Ipv4Addr`: `From` conversions with `u32`, `[u8; 4]` and `IpAddr`

## `From<Ipv4Addr>` for `IpAddr`

```rust
impl From<Ipv4Addr> for IpAddr {
    fn from(ipv4: Ipv4Addr) -> IpAddr;
}
```

Stable since 1.16.0; const is nightly-only: `const_convert`.

Copies this address to a new `IpAddr::V4`.

### Examples

```rust
use std::net::{IpAddr, Ipv4Addr};

let addr = Ipv4Addr::new(127, 0, 0, 1);

assert_eq!(
    IpAddr::V4(addr),
    IpAddr::from(addr)
)
```

## `From<Ipv4Addr>` for `u32`

```rust
impl From<Ipv4Addr> for u32 {
    fn from(ip: Ipv4Addr) -> u32;
}
```

Stable since 1.1.0; const is nightly-only: `const_convert`.

Uses [`Ipv4Addr::to_bits`](bits-to-bits-and-from-bits.md#to_bits) to convert an IPv4 address to a host byte order `u32`.

## `From<u32>` for `Ipv4Addr`

```rust
impl From<u32> for Ipv4Addr {
    fn from(ip: u32) -> Ipv4Addr;
}
```

Stable since 1.1.0; const is nightly-only: `const_convert`.

Uses [`Ipv4Addr::from_bits`](bits-to-bits-and-from-bits.md#from_bits) to convert a host byte order `u32` into an IPv4 address.

## `From<[u8; 4]>` for `Ipv4Addr`

```rust
impl From<[u8; 4]> for Ipv4Addr {
    fn from(octets: [u8; 4]) -> Ipv4Addr;
}
```

Stable since 1.9.0; const is nightly-only: `const_convert`.

Creates an `Ipv4Addr` from a four element byte array.

### Examples

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::from([13u8, 12u8, 11u8, 10u8]);
assert_eq!(Ipv4Addr::new(13, 12, 11, 10), addr);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1168).
