# `UdpSocket`: `multicast_loop_v4`, `multicast_loop_v6` and their setters

## `set_multicast_loop_v4`

```rust
pub fn set_multicast_loop_v4(&self, multicast_loop_v4: bool) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Sets the value of the `IP_MULTICAST_LOOP` option for this socket.

If enabled, multicast packets will be looped back to the local socket.
Note that this might not have any effect on IPv6 sockets.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_multicast_loop_v4(false).expect("set_multicast_loop_v4 should succeed");
```

## `multicast_loop_v4`

```rust
pub fn multicast_loop_v4(&self) -> Result<bool>
```

`impl UdpSocket`. Stable since 1.9.0.

Gets the value of the `IP_MULTICAST_LOOP` option for this socket.

For more information about this option, see [`UdpSocket::set_multicast_loop_v4`](#set_multicast_loop_v4).

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_multicast_loop_v4(false).expect("set_multicast_loop_v4 should succeed");
assert_eq!(socket.multicast_loop_v4().unwrap(), false);
```

## `set_multicast_loop_v6`

```rust
pub fn set_multicast_loop_v6(&self, multicast_loop_v6: bool) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Sets the value of the `IPV6_MULTICAST_LOOP` option for this socket.

Controls whether this socket sees the multicast packets it sends itself.
Note that this might not have any affect on IPv4 sockets.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("[::1]:34254").expect("bind should succeed");
socket.set_multicast_loop_v6(false).expect("set_multicast_loop_v6 should succeed");
```

## `multicast_loop_v6`

```rust
pub fn multicast_loop_v6(&self) -> Result<bool>
```

`impl UdpSocket`. Stable since 1.9.0.

Gets the value of the `IPV6_MULTICAST_LOOP` option for this socket.

For more information about this option, see [`UdpSocket::set_multicast_loop_v6`](#set_multicast_loop_v6).

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("[::1]:34254").expect("bind should succeed");
socket.set_multicast_loop_v6(false).expect("set_multicast_loop_v6 should succeed");
assert_eq!(socket.multicast_loop_v6().unwrap(), false);
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L456).
