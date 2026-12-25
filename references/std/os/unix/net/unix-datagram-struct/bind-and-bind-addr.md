# `std::os::unix::net::UnixDatagram`: `bind` and `bind_addr`

## `bind`

```rust
pub fn bind<P: AsRef<Path>>(path: P) -> Result<UnixDatagram>
```

`impl UnixDatagram`. Stable since 1.10.0.

Creates a Unix datagram socket bound to the given path.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

let sock = match UnixDatagram::bind("/path/to/the/socket") {
    Ok(sock) => sock,
    Err(e) => {
        println!("Couldn't bind: {e:?}");
        return
    }
};
```

## `bind_addr`

```rust
pub fn bind_addr(socket_addr: &SocketAddr) -> Result<UnixDatagram>
```

`impl UnixDatagram`. Stable since 1.70.0.

Creates a Unix datagram socket bound to an address.

### Examples

```rust,ignore
use std::os::unix::net::{UnixDatagram};

fn main() -> std::io::Result<()> {
    let sock1 = UnixDatagram::bind("path/to/socket")?;
    let addr = sock1.local_addr()?;

    let sock2 = match UnixDatagram::bind_addr(&addr) {
        Ok(sock) => sock,
        Err(err) => {
            println!("Couldn't bind: {err:?}");
            return Err(err);
        }
    };
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L98).
