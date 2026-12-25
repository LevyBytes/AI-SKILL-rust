# `std::net::TcpListener` struct

`std::net::TcpListener`.

```rust
pub struct TcpListener(/* private fields */);
```

Stable since 1.0.0.

A TCP socket server, listening for connections.

After creating a `TcpListener` by [`bind`](bind.md)ing it to a socket address, it listens
for incoming TCP connections. These can be accepted by calling [`accept`](accept.md) or by
iterating over the [`Incoming`](../incoming-and-into-incoming-structs.md) iterator returned by [`incoming`](incoming-and-into-incoming.md#incoming).

The socket will be closed when the value is dropped.

The Transmission Control Protocol is specified in [IETF RFC 793](https://tools.ietf.org/html/rfc793).

## Examples

```rust,no_run
use std::net::{TcpListener, TcpStream};

fn handle_client(stream: TcpStream) {
    // ...
}

fn main() -> std::io::Result<()> {
    let listener = TcpListener::bind("127.0.0.1:80")?;

    // accept connections and process them serially
    for stream in listener.incoming() {
        handle_client(stream?);
    }
    Ok(())
}
```

## Trait implementations

```rust
impl Debug for TcpListener
impl AsRawSocket for TcpListener
impl FromRawSocket for TcpListener
impl IntoRawSocket for TcpListener
impl AsSocket for TcpListener
impl From<TcpListener> for OwnedSocket
impl From<OwnedSocket> for TcpListener
impl AsFd for TcpListener
impl From<TcpListener> for OwnedFd
impl From<OwnedFd> for TcpListener
impl AsRawFd for TcpListener
impl FromRawFd for TcpListener
impl IntoRawFd for TcpListener
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L99).
