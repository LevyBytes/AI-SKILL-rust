# `TcpStream`: `keepalive` and `set_keepalive`

## `set_keepalive`

```rust
pub fn set_keepalive(&self, keepalive: bool) -> Result<()>
```

`impl TcpStream`. Nightly-only: `tcp_keepalive`.

Sets the value of the `SO_KEEPALIVE` option on this socket.

If set to `true`, the operating system will periodically send keepalive
probes on an idle connection to verify that the remote peer is still
reachable. If the peer fails to respond after a system-determined number
of probes, the connection is considered broken and subsequent I/O calls
will return an error.

This is useful for detecting dead peers on long-lived connections where
no application-level traffic is exchanged, such as database or SSH
connections.

The timing and frequency of keepalive probes are controlled by
system-level settings and are not configured by this method alone.

### Examples

```rust,no_run
#![feature(tcp_keepalive)]

use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_keepalive(true).expect("set_keepalive should succeed");
```

## `keepalive`

```rust
pub fn keepalive(&self) -> Result<bool>
```

`impl TcpStream`. Nightly-only: `tcp_keepalive`.

Gets the value of the `SO_KEEPALIVE` option on this socket.

For more information about this option, see [`TcpStream::set_keepalive`](#set_keepalive).

### Examples

```rust,no_run
#![feature(tcp_keepalive)]

use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_keepalive(true).expect("set_keepalive should succeed");
assert_eq!(stream.keepalive().unwrap_or(false), true);
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L504).
