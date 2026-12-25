# `std::os::windows::net::UnixStream`: `local_addr` and `peer_addr`

## `local_addr`

```rust
pub fn local_addr(&self) -> Result<SocketAddr>
```

`impl UnixStream`. Nightly-only: `windows_unix_domain_sockets`.

Returns the socket address of the local half of this connection.

### Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixStream;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    let addr = socket.local_addr().expect("Couldn't get local address");
    Ok(())
}
```

## `peer_addr`

```rust
pub fn peer_addr(&self) -> Result<SocketAddr>
```

`impl UnixStream`. Nightly-only: `windows_unix_domain_sockets`.

Returns the socket address of the remote half of this connection.

### Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixStream;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    let addr = socket.peer_addr().expect("Couldn't get peer address");
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/stream.rs#L129).
