# `std::os::unix::net::UnixStream`: `connect` and `connect_addr`

## `connect`

```rust
pub fn connect<P: AsRef<Path>>(path: P) -> Result<UnixStream>
```

`impl UnixStream`. Stable since 1.10.0.

Connects to the socket named by `path`.

### Examples

```rust,ignore
use std::os::unix::net::UnixStream;

let socket = match UnixStream::connect("/tmp/sock") {
    Ok(sock) => sock,
    Err(e) => {
        println!("Couldn't connect: {e:?}");
        return
    }
};
```

## `connect_addr`

```rust
pub fn connect_addr(socket_addr: &SocketAddr) -> Result<UnixStream>
```

`impl UnixStream`. Stable since 1.70.0.

Connects to the socket specified by [`address`](../socket-addr-struct/socket-addr-struct.md).

### Examples

```rust,ignore
use std::os::unix::net::{UnixListener, UnixStream};

fn main() -> std::io::Result<()> {
    let listener = UnixListener::bind("/path/to/the/socket")?;
    let addr = listener.local_addr()?;

    let sock = match UnixStream::connect_addr(&addr) {
        Ok(sock) => sock,
        Err(e) => {
            println!("Couldn't connect: {e:?}");
            return Err(e)
        }
    };
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L116).
