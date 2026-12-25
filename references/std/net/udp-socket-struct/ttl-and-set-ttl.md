# `UdpSocket`: `ttl` and `set_ttl`

## `set_ttl`

```rust
pub fn set_ttl(&self, ttl: u32) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Sets the value for the `IP_TTL` option on this socket.

This value sets the time-to-live field that is used in every packet sent
from this socket.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_ttl(42).expect("set_ttl should succeed");
```

## `ttl`

```rust
pub fn ttl(&self) -> Result<u32>
```

`impl UdpSocket`. Stable since 1.9.0.

Gets the value of the `IP_TTL` option for this socket.

For more information about this option, see [`UdpSocket::set_ttl`](#set_ttl).

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_ttl(42).expect("set_ttl should succeed");
assert_eq!(socket.ttl().unwrap(), 42);
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L570).
