# `TcpStream`: `take_error`

```rust
pub fn take_error(&self) -> Result<Option<Error>>
```

`impl TcpStream`. Stable since 1.9.0.

Gets the value of the `SO_ERROR` option on this socket.

This will retrieve the stored error in the underlying socket, clearing
the field in the process. This can be useful for checking errors between
calls.

## Examples

```rust,no_run
use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.take_error().expect("No error was expected...");
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L624).
