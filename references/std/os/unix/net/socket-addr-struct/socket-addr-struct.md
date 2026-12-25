# `std::os::unix::net::SocketAddr` struct

`std::os::unix::net::SocketAddr`.

```rust
pub struct SocketAddr { /* private fields */ }
```

Stable since 1.10.0.

An address associated with a Unix socket.

## Examples

```rust,ignore
use std::os::unix::net::UnixListener;

let socket = match UnixListener::bind("/tmp/sock") {
    Ok(sock) => sock,
    Err(e) => {
        println!("Couldn't bind: {e:?}");
        return
    }
};
let addr = socket.local_addr().expect("Couldn't get local address");
```

## Trait implementations

```rust
impl Clone for SocketAddr
impl SocketAddrExt for SocketAddr
impl Debug for SocketAddr
```

Source: [`addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/addr.rs#L94).
