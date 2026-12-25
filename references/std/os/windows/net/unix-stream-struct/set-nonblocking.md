# `std::os::windows::net::UnixStream`: `set_nonblocking`

```rust
pub fn set_nonblocking(&self, nonblocking: bool) -> Result<()>
```

`impl UnixStream`. Nightly-only: `windows_unix_domain_sockets`.

Moves the socket into or out of nonblocking mode.

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixStream;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    socket.set_nonblocking(true).expect("Couldn't set nonblocking");
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/stream.rs#L188).
