# `std::os::windows::net::UnixListener`: `accept`

```rust
pub fn accept(&self) -> Result<(UnixStream, SocketAddr)>
```

`impl UnixListener`. Nightly-only: `windows_unix_domain_sockets`.

Accepts a new incoming connection to this listener.

This function will block the calling thread until a new Unix connection
is established. When established, the corresponding [`UnixStream`](../unix-stream-struct/unix-stream-struct.md) and
the remote peer's address will be returned.

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixListener;

fn main() -> std::io::Result<()> {
    let listener = UnixListener::bind("/path/to/the/socket")?;

    match listener.accept() {
        Ok((socket, addr)) => println!("Got a client: {addr:?}"),
        Err(e) => println!("accept function failed: {e:?}"),
    }
    Ok(())
}
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/listener.rs#L143).
