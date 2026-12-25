# `UdpSocket`: `take_error`

```rust
pub fn take_error(&self) -> Result<Option<Error>>
```

`impl UdpSocket`. Stable since 1.9.0.

Gets the value of the `SO_ERROR` option on this socket.

[Reads the stored error of the socket and clears it](../tcp-stream-struct/take-error.md).

## Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
match socket.take_error() {
    Ok(Some(error)) => println!("UdpSocket error: {error:?}"),
    Ok(None) => println!("No error"),
    Err(error) => println!("UdpSocket.take_error failed: {error:?}"),
}
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L649).
