# `UdpSocket`: `multicast_ttl_v4` and `set_multicast_ttl_v4`

## `set_multicast_ttl_v4`

```rust
pub fn set_multicast_ttl_v4(&self, multicast_ttl_v4: u32) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Sets the value of the `IP_MULTICAST_TTL` option for this socket.

Indicates the time-to-live value of outgoing multicast packets for
this socket. The default value is 1 which means that multicast packets
don't leave the local network unless explicitly requested.

Note that this might not have any effect on IPv6 sockets.

Since the underlying socket option value is byte-sized,
any value above 255 will result in an error.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_multicast_ttl_v4(42).expect("set_multicast_ttl_v4 should succeed");
```

## `multicast_ttl_v4`

```rust
pub fn multicast_ttl_v4(&self) -> Result<u32>
```

`impl UdpSocket`. Stable since 1.9.0.

Gets the value of the `IP_MULTICAST_TTL` option for this socket.

For more information about this option, see [`UdpSocket::set_multicast_ttl_v4`](#set_multicast_ttl_v4).

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_multicast_ttl_v4(42).expect("set_multicast_ttl_v4 should succeed");
assert_eq!(socket.multicast_ttl_v4().unwrap(), 42);
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L498).
