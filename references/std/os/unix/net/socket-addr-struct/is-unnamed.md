# `std::os::unix::net::SocketAddr`: `is_unnamed`

```rust
#[must_use]
pub fn is_unnamed(&self) -> bool
```

`impl SocketAddr`. Stable since 1.10.0.

Returns `true` if the address is unnamed.

## Examples

A named address:

```rust,ignore
use std::os::unix::net::UnixListener;

fn main() -> std::io::Result<()> {
    let socket = UnixListener::bind("/tmp/sock")?;
    let addr = socket.local_addr().expect("Couldn't get local address");
    assert_eq!(addr.is_unnamed(), false);
    Ok(())
}
```

An unnamed address:

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let socket = UnixDatagram::unbound()?;
    let addr = socket.local_addr().expect("Couldn't get local address");
    assert_eq!(addr.is_unnamed(), true);
    Ok(())
}
```

Source: [`addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/addr.rs#L212).
