# `TcpListener`: `accept`

```rust
pub fn accept(&self) -> Result<(TcpStream, SocketAddr)>
```

`impl TcpListener`. Stable since 1.0.0.

Accept a new incoming connection from this listener.

This function will block the calling thread until a new TCP connection
is established. When established, the corresponding [`TcpStream`](../tcp-stream-struct/tcp-stream-struct.md) and the
remote peer's address will be returned.

## Errors

Some errors this function returns do not indicate a problem with the
listener itself, and a program serving a long-lived listener will
usually want to handle them and keep accepting connections rather than
treat them as fatal. These include, but are not limited to:

- An error specific to a single incoming connection that failed before
  it could be accepted, such as one aborted by the peer
  ([`ConnectionAborted`](../../../core/io/error-kind-enum/error-kind-enum.md)). A later call may succeed immediately.
- An error from reaching the per-process or system-wide open file
  descriptor limit. The call can be retried once other file descriptors
  have been closed, typically after a short delay.
- An error from failing to allocate memory while accepting a connection
  ([`OutOfMemory`](../../../core/io/error-kind-enum/error-kind-enum.md)).

Which errors can occur is platform-specific. On Unix, [`Interrupted`](../../../core/io/error-kind-enum/error-kind-enum.md)
errors are retried internally rather than being returned.

## Examples

```rust,no_run
use std::net::TcpListener;

let listener = TcpListener::bind("127.0.0.1:8080").unwrap();
match listener.accept() {
    Ok((_socket, addr)) => println!("new client: {addr:?}"),
    Err(e) => println!("couldn't get client: {e:?}"),
}
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L915).
