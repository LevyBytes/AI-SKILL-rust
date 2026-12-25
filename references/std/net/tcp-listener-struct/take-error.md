# `TcpListener`: `take_error`

```rust
pub fn take_error(&self) -> Result<Option<Error>>
```

`impl TcpListener`. Stable since 1.9.0.

Gets the value of the `SO_ERROR` option on this socket.

[Reads the stored error of the socket and clears it](../tcp-stream-struct/take-error.md).

## Examples

```rust,no_run
use std::net::TcpListener;

let listener = TcpListener::bind("127.0.0.1:80").unwrap();
listener.take_error().expect("`take_error` should succeed");
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L1064).
