# `IpAddr`: `From` an `Ipv4Addr`, `Ipv6Addr` or `[u8; 4]`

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

## `From<Ipv6Addr>` for `IpAddr`

```rust
impl From<Ipv6Addr> for IpAddr {
    fn from(ipv6: Ipv6Addr) -> IpAddr;
}
```

Stable since 1.16.0; const is nightly-only: `const_convert`.

Copies this address to a new `IpAddr::V6`.

### Examples

```rust
use std::net::{IpAddr, Ipv6Addr};

let addr = Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff);

assert_eq!(
    IpAddr::V6(addr),
    IpAddr::from(addr)
);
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

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1168).
