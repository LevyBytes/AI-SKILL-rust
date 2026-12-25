# `IpAddr`: `to_canonical`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_canonical(&self) -> IpAddr
```

`impl IpAddr`. Stable since 1.75.0; const since 1.75.0.

Converts this address to an `IpAddr::V4` if it is an IPv4-mapped IPv6
address, otherwise returns `self` as-is.

## Examples

```rust
use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

let localhost_v4 = Ipv4Addr::new(127, 0, 0, 1);

assert_eq!(IpAddr::V4(localhost_v4).to_canonical(), localhost_v4);
assert_eq!(IpAddr::V6(localhost_v4.to_ipv6_mapped()).to_canonical(), localhost_v4);
assert_eq!(IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)).to_canonical().is_loopback(), true);
assert_eq!(IpAddr::V6(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0x7f00, 0x1)).is_loopback(), false);
assert_eq!(IpAddr::V6(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0x7f00, 0x1)).to_canonical().is_loopback(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L526).
