# `std::os::windows::net::UnixListener`: `set_nonblocking`

```rust
pub fn set_nonblocking(&self, nonblocking: bool) -> Result<()>
```

`impl UnixListener`. Nightly-only: `windows_unix_domain_sockets`.

Moves the socket into or out of nonblocking mode.

[Nonblocking `accept`, and the error kind `WouldBlock`](../../../../net/tcp-listener-struct/set-nonblocking.md).

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixListener;

fn main() -> std::io::Result<()> {
    let listener = UnixListener::bind("/path/to/the/socket")?;
    listener.set_nonblocking(true).expect("Couldn't set non blocking");
    Ok(())
}
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/listener.rs#L214).
