# `std::os::unix::net::UnixDatagram`: `peek` and `peek_from`

## `peek`

```rust
pub fn peek(&self, buf: &mut [u8]) -> Result<usize>
```

`impl UnixDatagram`. Nightly-only: `unix_socket_peek`.

[Data stays in the queue; the result is the number of bytes peeked](../../../../net/tcp-stream-struct/peek.md).

Successive calls return the same data. This is accomplished by passing
`MSG_PEEK` as a flag to the underlying `recv` system call.

### Examples

```rust,ignore
#![feature(unix_socket_peek)]

use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let socket = UnixDatagram::bind("/tmp/sock")?;
    let mut buf = [0; 10];
    let len = socket.peek(&mut buf).expect("peek failed");
    Ok(())
}
```

## `peek_from`

```rust
pub fn peek_from(&self, buf: &mut [u8]) -> Result<(usize, SocketAddr)>
```

`impl UnixDatagram`. Nightly-only: `unix_socket_peek`.

Receives a single datagram message on the socket, without removing it from the
queue. On success, returns the number of bytes read and the origin.

[`buf` must hold the whole message; excess bytes may be discarded](../../../../net/udp-socket-struct/peek-and-peek-from.md#peek_from).

Successive calls return the same data. This is accomplished by passing
`MSG_PEEK` as a flag to the underlying `recvfrom` system call.

Do not use this function to implement busy waiting, instead use `libc::poll` to
synchronize IO events on one or more sockets.

### Examples

```rust,ignore
#![feature(unix_socket_peek)]

use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let socket = UnixDatagram::bind("/tmp/sock")?;
    let mut buf = [0; 10];
    let (len, addr) = socket.peek_from(&mut buf).expect("peek failed");
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L949).
