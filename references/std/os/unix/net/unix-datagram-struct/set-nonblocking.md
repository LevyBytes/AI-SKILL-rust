# `std::os::unix::net::UnixDatagram`: `set_nonblocking`

```rust
pub fn set_nonblocking(&self, nonblocking: bool) -> Result<()>
```

`impl UnixDatagram`. Stable since 1.10.0.

Moves the socket into or out of nonblocking mode.

## Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.set_nonblocking(true).expect("set_nonblocking function failed");
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L854).
