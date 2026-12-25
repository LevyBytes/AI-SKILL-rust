# `Ipv4Addr`: `new`

```rust
#[must_use]
pub const fn new(a: u8, b: u8, c: u8, d: u8) -> Ipv4Addr
```

`impl Ipv4Addr`. Stable since 1.0.0; const since 1.32.0.

Creates a new IPv4 address from four eight-bit octets.

The result will represent the IP address `a`.`b`.`c`.`d`.

## Examples

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::new(127, 0, 0, 1);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L572).
