# `std::os::windows::net::UnixStream`: `shutdown`

```rust
pub fn shutdown(&self, how: Shutdown) -> Result<()>
```

`impl UnixStream`. Nightly-only: `windows_unix_domain_sockets`.

Shuts down the read, write, or both halves of this connection.

[Pending and future I/O calls return at once](../../../unix/net/unix-stream-struct/shutdown.md).

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixStream;
use std::net::Shutdown;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    socket.shutdown(Shutdown::Both).expect("shutdown function failed");
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/stream.rs#L303).
