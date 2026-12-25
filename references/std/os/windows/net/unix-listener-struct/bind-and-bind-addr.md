# `std::os::windows::net::UnixListener`: `bind` and `bind_addr`

## `bind`

```rust
pub fn bind<P: AsRef<Path>>(path: P) -> Result<UnixListener>
```

`impl UnixListener`. Nightly-only: `windows_unix_domain_sockets`.

Creates a new `UnixListener` bound to the specified socket.

### Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixListener;

let listener = match UnixListener::bind("/path/to/the/socket") {
    Ok(sock) => sock,
    Err(e) => {
        println!("Couldn't connect: {e:?}");
        return
    }
};
```

## `bind_addr`

```rust
pub fn bind_addr(socket_addr: &SocketAddr) -> Result<UnixListener>
```

`impl UnixListener`. Nightly-only: `windows_unix_domain_sockets`.

Creates a new `UnixListener` bound to the specified [`socket address`](../socket-addr-struct/socket-addr-struct.md).

### Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::{UnixListener};

fn main() -> std::io::Result<()> {
    let listener1 = UnixListener::bind("path/to/socket")?;
    let addr = listener1.local_addr()?;

    let listener2 = match UnixListener::bind_addr(&addr) {
        Ok(sock) => sock,
        Err(err) => {
            println!("Couldn't bind: {err:?}");
            return Err(err);
        }
    };
    Ok(())
}
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/listener.rs#L78).
