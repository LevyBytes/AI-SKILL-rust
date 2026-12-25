# `Ipv4Addr`: `parse_ascii`

```rust
pub fn parse_ascii(b: &[u8]) -> Result<Self, AddrParseError>
```

`impl Ipv4Addr`. Nightly-only: `addr_parse_ascii`.

Parse an IPv4 address from a slice of bytes.

```rust
#![feature(addr_parse_ascii)]

use std::net::Ipv4Addr;

let localhost = Ipv4Addr::new(127, 0, 0, 1);

assert_eq!(Ipv4Addr::parse_ascii(b"127.0.0.1"), Ok(localhost));
```

Source: [`parser.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/parser.rs#L327).
