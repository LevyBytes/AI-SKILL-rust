# `TcpListener`: `local_addr`

```rust
pub fn local_addr(&self) -> Result<SocketAddr>
```

`impl TcpListener`. Stable since 1.0.0.

Returns the local socket address of this listener.

## Examples

```rust,no_run
use std::net::{Ipv4Addr, SocketAddr, SocketAddrV4, TcpListener};

let listener = TcpListener::bind("127.0.0.1:8080").unwrap();
assert_eq!(listener.local_addr().unwrap(),
           SocketAddr::V4(SocketAddrV4::new(Ipv4Addr::new(127, 0, 0, 1), 8080)));
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L851).
