# `SocketAncillary`: `messages` and `truncated`

## `messages`

```rust
pub fn messages(&self) -> Messages<'_>
```

`impl<'a> SocketAncillary<'a>`. Nightly-only: `unix_socket_ancillary_data`.

Returns the iterator of the control messages.

## `truncated`

```rust
#[must_use]
pub fn truncated(&self) -> bool
```

`impl<'a> SocketAncillary<'a>`. Nightly-only: `unix_socket_ancillary_data`.

Is `true` if during a recv operation the ancillary was truncated.

### Example

```rust,ignore
#![feature(unix_socket_ancillary_data)]
use std::os::unix::net::{UnixStream, SocketAncillary};
use std::io::IoSliceMut;

fn main() -> std::io::Result<()> {
    let sock = UnixStream::connect("/tmp/sock")?;

    let mut ancillary_buffer = [0; 128];
    let mut ancillary = SocketAncillary::new(&mut ancillary_buffer[..]);

    let mut buf = [1; 8];
    let mut bufs = &mut [IoSliceMut::new(&mut buf[..])][..];
    sock.recv_vectored_with_ancillary(bufs, &mut ancillary)?;

    println!("Is truncated: {}", ancillary.truncated());
    Ok(())
}
```

Source: [`ancillary.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/ancillary.rs#L668).
