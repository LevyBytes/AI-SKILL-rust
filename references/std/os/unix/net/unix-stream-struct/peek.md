# `std::os::unix::net::UnixStream`: `peek`

```rust
pub fn peek(&self, buf: &mut [u8]) -> Result<usize>
```

`impl UnixStream`. Nightly-only: `unix_socket_peek`.

[Data stays in the queue; the result is the number of bytes peeked](../../../../net/tcp-stream-struct/peek.md).

Successive calls return the same data. This is accomplished by passing
`MSG_PEEK` as a flag to the underlying `recv` system call.

## Examples

```rust,ignore
#![feature(unix_socket_peek)]

use std::os::unix::net::UnixStream;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    let mut buf = [0; 10];
    let len = socket.peek(&mut buf).expect("peek failed");
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L528).
