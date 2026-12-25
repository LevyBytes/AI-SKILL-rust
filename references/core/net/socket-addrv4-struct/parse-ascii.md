# `SocketAddrV4`: `parse_ascii`

```rust
pub fn parse_ascii(b: &[u8]) -> Result<Self, AddrParseError>
```

`impl SocketAddrV4`. Nightly-only: `addr_parse_ascii`.

Parse an IPv4 socket address from a slice of bytes.

```rust
#![feature(addr_parse_ascii)]

use std::net::{Ipv4Addr, SocketAddrV4};

let socket = SocketAddrV4::new(Ipv4Addr::new(127, 0, 0, 1), 8080);

assert_eq!(SocketAddrV4::parse_ascii(b"127.0.0.1:8080"), Ok(socket));
```

Source: [`parser.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/parser.rs#L384).
