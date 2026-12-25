# `std::os::windows::net::SocketAddr`: `is_unnamed`

```rust
pub fn is_unnamed(&self) -> bool
```

`impl SocketAddr`. Nightly-only: `windows_unix_domain_sockets`.

Returns `true` if the address is unnamed.

## Examples

A named address:

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixListener;

fn main() -> std::io::Result<()> {
    let socket = UnixListener::bind("/tmp/sock")?;
    let addr = socket.local_addr().expect("Couldn't get local address");
    assert_eq!(addr.is_unnamed(), false);
    Ok(())
}
```

Source: [`addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/addr.rs#L169).
