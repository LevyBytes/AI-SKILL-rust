# `std::os::unix::net::UnixDatagram`: `unbound`

```rust
pub fn unbound() -> Result<UnixDatagram>
```

`impl UnixDatagram`. Stable since 1.10.0.

Creates a Unix Datagram socket which is not bound to any address.

## Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

let sock = match UnixDatagram::unbound() {
    Ok(sock) => sock,
    Err(e) => {
        println!("Couldn't unbound: {e:?}");
        return
    }
};
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L161).
