# `TcpStream`: `nodelay` and `set_nodelay`

## `set_nodelay`

```rust
pub fn set_nodelay(&self, nodelay: bool) -> Result<()>
```

`impl TcpStream`. Stable since 1.9.0.

Sets the value of the `TCP_NODELAY` option on this socket.

If set, this option disables the Nagle algorithm. This means that
segments are always sent as soon as possible, even if there is only a
small amount of data. When not set, data is buffered until there is a
sufficient amount to send out, thereby avoiding the frequent sending of
small packets.

### Examples

```rust,no_run
use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_nodelay(true).expect("set_nodelay should succeed");
```

## `nodelay`

```rust
pub fn nodelay(&self) -> Result<bool>
```

`impl TcpStream`. Stable since 1.9.0.

Gets the value of the `TCP_NODELAY` option on this socket.

For more information about this option, see [`TcpStream::set_nodelay`](#set_nodelay).

### Examples

```rust,no_run
use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_nodelay(true).expect("set_nodelay should succeed");
assert_eq!(stream.nodelay().unwrap_or(false), true);
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L547).
