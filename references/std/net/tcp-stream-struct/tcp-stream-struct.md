# `std::net::TcpStream` struct

`std::net::TcpStream`.

```rust
pub struct TcpStream(/* private fields */);
```

Stable since 1.0.0.

A TCP stream between a local and a remote socket.

After creating a `TcpStream` by either [`connect`](connect-and-connect-timeout.md#connect)ing to a remote host or
[`accept`](../tcp-listener-struct/accept.md)ing a connection on a [`TcpListener`](../tcp-listener-struct/tcp-listener-struct.md), data can be transmitted
by [reading](../../../alloc/io/read-trait/read-trait.md) and [writing](../../../core/io/write-trait/write-trait.md) to it.

The connection will be closed when the value is dropped. The reading and writing
portions of the connection can also be shut down individually with the [`shutdown`](shutdown.md)
method.

The Transmission Control Protocol is specified in [IETF RFC 793](https://tools.ietf.org/html/rfc793).

## Examples

```rust,no_run
use std::io::prelude::*;
use std::net::TcpStream;

fn main() -> std::io::Result<()> {
    let mut stream = TcpStream::connect("127.0.0.1:34254")?;

    stream.write(&[1])?;
    stream.read(&mut [0; 128])?;
    Ok(())
} // the stream is closed here
```

## Platform-specific Behavior

On Unix, writes to the underlying socket in `SOCK_STREAM` mode are made with
`MSG_NOSIGNAL` flag. This suppresses the emission of the  `SIGPIPE` signal when writing
to disconnected socket. In some cases, getting a `SIGPIPE` would trigger process termination.

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L63).
