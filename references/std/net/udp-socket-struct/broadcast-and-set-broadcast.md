# `UdpSocket`: `broadcast` and `set_broadcast`

## `set_broadcast`

```rust
pub fn set_broadcast(&self, broadcast: bool) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Sets the value of the `SO_BROADCAST` option for this socket.

When enabled, this socket is allowed to send packets to a broadcast
address.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_broadcast(false).expect("set_broadcast should succeed");
```

## `broadcast`

```rust
pub fn broadcast(&self) -> Result<bool>
```

`impl UdpSocket`. Stable since 1.9.0.

Gets the value of the `SO_BROADCAST` option for this socket.

For more information about this option, see [`UdpSocket::set_broadcast`](#set_broadcast).

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_broadcast(false).expect("set_broadcast should succeed");
assert_eq!(socket.broadcast().unwrap(), false);
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L420).
