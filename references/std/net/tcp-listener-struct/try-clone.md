# `TcpListener`: `try_clone`

```rust
pub fn try_clone(&self) -> Result<TcpListener>
```

`impl TcpListener`. Stable since 1.0.0.

Creates a new independently owned handle to the underlying socket.

The returned [`TcpListener`](tcp-listener-struct.md) is a reference to the same socket that this
object references. Both handles can be used to accept incoming
connections and options set on one listener will affect the other.

## Examples

```rust,no_run
use std::net::TcpListener;

let listener = TcpListener::bind("127.0.0.1:8080").unwrap();
let listener_clone = listener.try_clone().unwrap();
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L870).
