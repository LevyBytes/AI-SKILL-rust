# `Ipv6Addr`: `From` a `[u8; 16]` or `[u16; 8]`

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

## `From<[u16; 8]>` for `Ipv6Addr`

```rust
impl From<[u16; 8]> for Ipv6Addr {
    fn from(segments: [u16; 8]) -> Ipv6Addr;
}
```

Stable since 1.16.0; const is nightly-only: `const_convert`.

Creates an `Ipv6Addr` from an eight element 16-bit array.

### Examples

```rust
use std::net::Ipv6Addr;

let addr = Ipv6Addr::from([
    0x20du16, 0x20cu16, 0x20bu16, 0x20au16,
    0x209u16, 0x208u16, 0x207u16, 0x206u16,
]);
assert_eq!(
    Ipv6Addr::new(
        0x20d, 0x20c, 0x20b, 0x20a,
        0x209, 0x208, 0x207, 0x206,
    ),
    addr
);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L2330).
