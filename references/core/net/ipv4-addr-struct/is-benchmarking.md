# `Ipv4Addr`: `is_benchmarking`

```rust
#[must_use]
pub const fn is_benchmarking(&self) -> bool
```

`impl Ipv4Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this address part of the `198.18.0.0/15` range, which is reserved for
network devices benchmarking.

This range is defined in [IETF RFC 2544](https://tools.ietf.org/html/rfc2544) as `192.18.0.0` through
`198.19.255.255` but [errata 423](https://www.rfc-editor.org/errata/eid423) corrects it to `198.18.0.0/15`.

## Examples

```rust
#![feature(ip)]
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::new(198, 17, 255, 255).is_benchmarking(), false);
assert_eq!(Ipv4Addr::new(198, 18, 0, 0).is_benchmarking(), true);
assert_eq!(Ipv4Addr::new(198, 19, 255, 255).is_benchmarking(), true);
assert_eq!(Ipv4Addr::new(198, 20, 0, 0).is_benchmarking(), false);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L979).
