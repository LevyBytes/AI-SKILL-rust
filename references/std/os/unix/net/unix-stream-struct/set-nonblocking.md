# `std::os::unix::net::UnixStream`: `set_nonblocking`

```rust
pub fn set_nonblocking(&self, nonblocking: bool) -> Result<()>
```

`impl UnixStream`. Stable since 1.10.0.

Moves the socket into or out of nonblocking mode.

## Examples

```rust,ignore
use std::os::unix::net::UnixStream;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    socket.set_nonblocking(true).expect("Couldn't set nonblocking");
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L428).
