# `Ipv6Addr`: `parse_ascii`

```rust
pub fn parse_ascii(b: &[u8]) -> Result<Self, AddrParseError>
```

`impl Ipv6Addr`. Nightly-only: `addr_parse_ascii`.

Parse an IPv6 address from a slice of bytes.

```rust
#![feature(addr_parse_ascii)]

use std::net::Ipv6Addr;

let localhost = Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1);

assert_eq!(Ipv6Addr::parse_ascii(b"::1"), Ok(localhost));
```

Source: [`parser.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/parser.rs#L358).
