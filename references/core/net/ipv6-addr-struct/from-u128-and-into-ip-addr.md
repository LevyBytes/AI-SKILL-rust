# `Ipv6Addr`: `From` conversions with `u128` and `IpAddr`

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

## `From<Ipv6Addr>` for `u128`

```rust
impl From<Ipv6Addr> for u128 {
    fn from(ip: Ipv6Addr) -> u128;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Uses [`Ipv6Addr::to_bits`](bits-to-bits-and-from-bits.md#to_bits) to convert an IPv6 address to a host byte order `u128`.

## `From<u128>` for `Ipv6Addr`

```rust
impl From<u128> for Ipv6Addr {
    fn from(ip: u128) -> Ipv6Addr;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Uses [`Ipv6Addr::from_bits`](bits-to-bits-and-from-bits.md#from_bits) to convert a host byte order `u128` to an IPv6 address.

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1191).
