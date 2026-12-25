# `Ipv6Addr`: `is_documentation` and `is_benchmarking`

## `is_documentation`

```rust
#[must_use]
pub const fn is_documentation(&self) -> bool
```

`impl Ipv6Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is an address reserved for documentation
(`2001:db8::/32` and `3fff::/20`).

This property is defined by [IETF RFC 3849](https://tools.ietf.org/html/rfc3849) and [IETF RFC 9637](https://tools.ietf.org/html/rfc9637).

### Examples

```rust
#![feature(ip)]

use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).is_documentation(), false);
assert_eq!(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 0).is_documentation(), true);
assert_eq!(Ipv6Addr::new(0x3fff, 0, 0, 0, 0, 0, 0, 0).is_documentation(), true);
```

## `is_benchmarking`

```rust
#[must_use]
pub const fn is_benchmarking(&self) -> bool
```

`impl Ipv6Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if this is an address reserved for benchmarking (`2001:2::/48`).

This property is defined in [IETF RFC 5180](https://tools.ietf.org/html/rfc5180), where it is mistakenly specified as covering the range `2001:0200::/48`.
This is corrected in [IETF RFC Errata 1752](https://www.rfc-editor.org/errata_search.php?eid=1752) to `2001:0002::/48`.

```rust
#![feature(ip)]

use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc613, 0x0).is_benchmarking(), false);
assert_eq!(Ipv6Addr::new(0x2001, 0x2, 0, 0, 0, 0, 0, 0).is_benchmarking(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1840).
