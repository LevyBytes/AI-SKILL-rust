# `TcpListener`: `incoming` and `into_incoming`

## `incoming`

```rust
pub fn incoming(&self) -> Incoming<'_>
```

`impl TcpListener`. Stable since 1.0.0.

Returns an iterator over the connections being received on this
listener.

The returned iterator will never return [`None`](../../../core/option/option-enum/option-enum.md) and will also not yield
the peer's [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) structure. Iterating over it is equivalent to
calling [`TcpListener::accept`](accept.md) in a loop.

### Errors

Each connection yielded by the iterator can fail for the same reasons as
[`TcpListener::accept`](accept.md); see its documentation for details.

### Examples

```rust,no_run
use std::net::{TcpListener, TcpStream};

fn handle_connection(stream: TcpStream) {
   //...
}

fn main() -> std::io::Result<()> {
    let listener = TcpListener::bind("127.0.0.1:80")?;

    for stream in listener.incoming() {
        match stream {
            Ok(stream) => {
                handle_connection(stream);
            }
            Err(e) => { /* connection failed */ }
        }
    }
    Ok(())
}
```

## `into_incoming`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_incoming(self) -> IntoIncoming
```

`impl TcpListener`. Nightly-only: `tcplistener_into_incoming`.

Turn this into an iterator over the connections being received on this
listener.

The returned iterator will never return [`None`](../../../core/option/option-enum/option-enum.md) and will also not yield
the peer's [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) structure. Iterating over it is equivalent to
calling [`TcpListener::accept`](accept.md) in a loop.

### Errors

Each connection yielded by the iterator can fail for the same reasons as
[`TcpListener::accept`](accept.md); see its documentation for details.

### Examples

```rust,no_run
#![feature(tcplistener_into_incoming)]
use std::net::{TcpListener, TcpStream};

fn listen_on(port: u16) -> impl Iterator<Item = TcpStream> {
    let listener = TcpListener::bind(("127.0.0.1", port)).unwrap();
    listener.into_incoming()
        .filter_map(Result::ok) /* Ignore failed connections */
}

fn main() -> std::io::Result<()> {
    for stream in listen_on(80) {
        /* handle the connection here */
    }
    Ok(())
}
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L958).
