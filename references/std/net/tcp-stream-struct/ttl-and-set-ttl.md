# `TcpStream`: `ttl` and `set_ttl`

## `set_ttl`

```rust
pub fn set_ttl(&self, ttl: u32) -> Result<()>
```

`impl TcpStream`. Stable since 1.9.0.

Sets the value for the `IP_TTL` option on this socket.

This value sets the time-to-live field that is used in every packet sent
from this socket.

### Examples

```rust,no_run
use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_ttl(100).expect("set_ttl should succeed");
```

## `ttl`

```rust
pub fn ttl(&self) -> Result<u32>
```

`impl TcpStream`. Stable since 1.9.0.

Gets the value of the `IP_TTL` option for this socket.

For more information about this option, see [`TcpStream::set_ttl`](#set_ttl).

### Examples

```rust,no_run
use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_ttl(100).expect("set_ttl should succeed");
assert_eq!(stream.ttl().unwrap_or(0), 100);
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L585).
