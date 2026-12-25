# `std::os::windows::net::UnixListener`: `local_addr`

```rust
pub fn local_addr(&self) -> Result<SocketAddr>
```

`impl UnixListener`. Nightly-only: `windows_unix_domain_sockets`.

Returns the local socket address of this listener.

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixListener;

fn main() -> std::io::Result<()> {
    let listener = UnixListener::bind("/path/to/the/socket")?;
    let addr = listener.local_addr().expect("Couldn't get local address");
    Ok(())
}
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/listener.rs#L166).
