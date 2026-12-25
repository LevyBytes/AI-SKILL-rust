# `UdpSocket`: `try_clone`

```rust
pub fn try_clone(&self) -> Result<UdpSocket>
```

`impl UdpSocket`. Stable since 1.0.0.

Creates a new independently owned handle to the underlying socket.

The returned `UdpSocket` is a reference to the same socket that this
object references. Both handles will read and write the same port, and
options set on one socket will be propagated to the other.

## Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
let socket_clone = socket.try_clone().expect("try_clone should succeed");
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L276).
