# `SocketAddr`: `parse_ascii`

```rust
pub fn parse_ascii(b: &[u8]) -> Result<Self, AddrParseError>
```

`impl SocketAddr`. Nightly-only: `addr_parse_ascii`.

Parse a socket address from a slice of bytes.

```rust
#![feature(addr_parse_ascii)]

use std::net::{IpAddr, Ipv4Addr, Ipv6Addr, SocketAddr};

let socket_v4 = SocketAddr::new(IpAddr::V4(Ipv4Addr::new(127, 0, 0, 1)), 8080);
let socket_v6 = SocketAddr::new(IpAddr::V6(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1)), 8080);

assert_eq!(SocketAddr::parse_ascii(b"127.0.0.1:8080"), Ok(socket_v4));
assert_eq!(SocketAddr::parse_ascii(b"[::1]:8080"), Ok(socket_v6));
```

Source: [`parser.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/parser.rs#L438).
