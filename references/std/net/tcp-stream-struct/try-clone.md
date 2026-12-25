# `TcpStream`: `try_clone`

```rust
pub fn try_clone(&self) -> Result<TcpStream>
```

`impl TcpStream`. Stable since 1.0.0.

Creates a new independently owned handle to the underlying socket.

The returned `TcpStream` is a reference to the same stream that this
object references. Both handles will read and write the same stream of
data, and options set on one stream will be propagated to the other
stream.

## Examples

```rust,no_run
use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
let stream_clone = stream.try_clone().expect("clone should succeed");
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L267).
