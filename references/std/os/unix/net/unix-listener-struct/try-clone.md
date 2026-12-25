# `std::os::unix::net::UnixListener`: `try_clone`

```rust
pub fn try_clone(&self) -> Result<UnixListener>
```

`impl UnixListener`. Stable since 1.10.0.

Creates a new independently owned handle to the underlying socket.

The returned `UnixListener` is a reference to the same socket that this
object references. Both handles can be used to accept incoming
connections and options set on one listener will affect the other.

## Examples

```rust,ignore
use std::os::unix::net::UnixListener;

fn main() -> std::io::Result<()> {
    let listener = UnixListener::bind("/path/to/the/socket")?;
    let listener_copy = listener.try_clone().expect("try_clone failed");
    Ok(())
}
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/listener.rs#L208).
