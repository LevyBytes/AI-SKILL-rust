# `TcpStream`: `linger` and `set_linger`

## `set_linger`

```rust
pub fn set_linger(&self, linger: Option<Duration>) -> Result<()>
```

`impl TcpStream`. Nightly-only: `tcp_linger`.

Sets the value of the `SO_LINGER` option on this socket.

This value controls how the socket is closed when data remains
to be sent. If `SO_LINGER` is set, the socket will remain open
for the specified duration as the system attempts to send pending data.
Otherwise, the system may close the socket immediately, or wait for a
default timeout.

### Examples

```rust,no_run
#![feature(tcp_linger)]

use std::net::TcpStream;
use std::time::Duration;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_linger(Some(Duration::from_secs(0))).expect("set_linger should succeed");
```

## `linger`

```rust
pub fn linger(&self) -> Result<Option<Duration>>
```

`impl TcpStream`. Nightly-only: `tcp_linger`.

Gets the value of the `SO_LINGER` option on this socket.

For more information about this option, see [`TcpStream::set_linger`](#set_linger).

### Examples

```rust,no_run
#![feature(tcp_linger)]

use std::net::TcpStream;
use std::time::Duration;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_linger(Some(Duration::from_secs(0))).expect("set_linger should succeed");
assert_eq!(stream.linger().unwrap(), Some(Duration::from_secs(0)));
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L452).
