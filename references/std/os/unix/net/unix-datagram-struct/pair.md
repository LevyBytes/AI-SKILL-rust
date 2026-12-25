# `std::os::unix::net::UnixDatagram`: `pair`

```rust
pub fn pair() -> Result<(UnixDatagram, UnixDatagram)>
```

`impl UnixDatagram`. Stable since 1.10.0.

Creates an unnamed pair of connected sockets.

Returns two `UnixDatagrams`s which are connected to each other.

## Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

let (sock1, sock2) = match UnixDatagram::pair() {
    Ok((sock1, sock2)) => (sock1, sock2),
    Err(e) => {
        println!("Couldn't unbound: {e:?}");
        return
    }
};
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L185).
