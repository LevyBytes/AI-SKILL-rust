# `array`: `From<[u8; 4]>` for `Ipv4Addr` and `IpAddr`, and `From<[u8; 16]>` for `Ipv6Addr`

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

## `From<[u8; 4]>` for `IpAddr`

```rust
impl From<[u8; 4]> for IpAddr {
    fn from(octets: [u8; 4]) -> IpAddr;
}
```

Stable since 1.17.0; const is nightly-only: `const_convert`.

Creates an `IpAddr::V4` from a four element byte array.

### Examples

```rust
use std::net::{IpAddr, Ipv4Addr};

let addr = IpAddr::from([13u8, 12u8, 11u8, 10u8]);
assert_eq!(IpAddr::V4(Ipv4Addr::new(13, 12, 11, 10)), addr);
```

## `From<[u8; 16]>` for `Ipv6Addr`

```rust
impl From<[u8; 16]> for Ipv6Addr {
    fn from(octets: [u8; 16]) -> Ipv6Addr;
}
```

Stable since 1.9.0; const is nightly-only: `const_convert`.

Creates an `Ipv6Addr` from a sixteen element byte array.

### Examples

```rust
use std::net::Ipv6Addr;

let addr = Ipv6Addr::from([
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

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1325).
