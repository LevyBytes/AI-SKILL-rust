# `SocketAddr`: `is_ipv4` and `is_ipv6`

## `is_ipv4`

```rust
#[must_use]
pub const fn is_ipv4(&self) -> bool
```

`impl SocketAddr`. Stable since 1.16.0; const since 1.69.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if the [IP address](../ip-addr-enum/ip-addr-enum.md) in this `SocketAddr` is an
[`IPv4` address](../ip-addr-enum/ip-addr-enum.md), and [`false`](../../primitive-types/bool-type/bool-type.md) otherwise.

### Examples

```rust
use std::net::{IpAddr, Ipv4Addr, SocketAddr};

let socket = SocketAddr::new(IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)), 8080);
assert_eq!(socket.is_ipv4(), true);
assert_eq!(socket.is_ipv6(), false);
```

## `is_ipv6`

```rust
#[must_use]
pub const fn is_ipv6(&self) -> bool
```

`impl SocketAddr`. Stable since 1.16.0; const since 1.69.0.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if the [IP address](../ip-addr-enum/ip-addr-enum.md) in this `SocketAddr` is an
[`IPv6` address](../ip-addr-enum/ip-addr-enum.md), and [`false`](../../primitive-types/bool-type/bool-type.md) otherwise.

### Examples

```rust
use std::net::{IpAddr, Ipv6Addr, SocketAddr};

let socket = SocketAddr::new(IpAddr::V6(Ipv6Addr::new(0, 0, 0, 0, 0, 65535, 0, 1)), 8080);
assert_eq!(socket.is_ipv4(), false);
assert_eq!(socket.is_ipv6(), true);
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L284).
