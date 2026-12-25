# `IpAddr`: `is_documentation` and `is_benchmarking`

## `is_documentation`

```rust
#[must_use]
pub const fn is_documentation(&self) -> bool
```

`impl IpAddr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this address is in a range designated for documentation.

See the documentation for [`Ipv4Addr::is_documentation()`](../ipv4-addr-struct/is-documentation.md) and
[`Ipv6Addr::is_documentation()`](../ipv6-addr-struct/is-documentation-and-is-benchmarking.md#is_documentation) for more details.

### Examples

```rust
#![feature(ip)]

use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

assert_eq!(IpAddr::V4(Ipv4Addr::new(203, 0, 113, 6)).is_documentation(), true);
assert_eq!(
    IpAddr::V6(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 0)).is_documentation(),
    true
);
```

## `is_benchmarking`

```rust
#[must_use]
pub const fn is_benchmarking(&self) -> bool
```

`impl IpAddr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this address is in a range designated for benchmarking.

See the documentation for [`Ipv4Addr::is_benchmarking()`](../ipv4-addr-struct/is-benchmarking.md) and
[`Ipv6Addr::is_benchmarking()`](../ipv6-addr-struct/is-documentation-and-is-benchmarking.md#is_benchmarking) for more details.

### Examples

```rust
#![feature(ip)]

use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};

assert_eq!(IpAddr::V4(Ipv4Addr::new(198, 19, 255, 255)).is_benchmarking(), true);
assert_eq!(IpAddr::V6(Ipv6Addr::new(0x2001, 0x2, 0, 0, 0, 0, 0, 0)).is_benchmarking(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L431).
