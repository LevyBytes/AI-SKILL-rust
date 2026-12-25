# `std::os::windows::net::UnixStream`: `try_clone`

```rust
pub fn try_clone(&self) -> Result<UnixStream>
```

`impl UnixStream`. Nightly-only: `windows_unix_domain_sockets`.

Creates a new independently owned handle to the underlying socket.

The returned `UnixStream` is a reference to the same stream that this
object references. Both handles will read and write the same stream of
data, and options set on one stream will be propagated to the other
stream.

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixStream;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    let sock_copy = socket.try_clone().expect("Couldn't clone socket");
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/stream.rs#L348).
