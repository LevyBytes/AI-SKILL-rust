# `SocketAddrV6`: `parse_ascii`

```rust
pub fn parse_ascii(b: &[u8]) -> Result<Self, AddrParseError>
```

`impl SocketAddrV6`. Nightly-only: `addr_parse_ascii`.

Parse an IPv6 socket address from a slice of bytes.

```rust
#![feature(addr_parse_ascii)]

use std::net::{Ipv6Addr, SocketAddrV6};

let socket = SocketAddrV6::new(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 1), 8080, 0, 0);

assert_eq!(SocketAddrV6::parse_ascii(b"[2001:db8::1]:8080"), Ok(socket));
```

Source: [`parser.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/parser.rs#L410).
