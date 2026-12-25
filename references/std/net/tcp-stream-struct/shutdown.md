# `TcpStream`: `shutdown`

```rust
pub fn shutdown(&self, how: Shutdown) -> Result<()>
```

`impl TcpStream`. Stable since 1.0.0.

Shuts down the read, write, or both halves of this connection.

This function will cause all pending and future I/O on the specified
portions to return immediately with an appropriate value (see the
documentation of [`Shutdown`](../shutdown-enum.md)).

## Platform-specific behavior

Calling this function multiple times may result in different behavior,
depending on the operating system. On Linux, the second call will
return `Ok(())`, but on macOS, it will return `ErrorKind::NotConnected`.
This may change in the future.

## Examples

```rust,no_run
use std::net::{Shutdown, TcpStream};

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.shutdown(Shutdown::Both).expect("shutdown should succeed");
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L246).
