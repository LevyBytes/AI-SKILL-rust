# `std::os::unix::net::UnixListener`: `local_addr`

```rust
pub fn local_addr(&self) -> Result<SocketAddr>
```

`impl UnixListener`. Stable since 1.10.0.

Returns the local socket address of this listener.

## Examples

```rust,ignore
use std::os::unix::net::UnixListener;

fn main() -> std::io::Result<()> {
    let listener = UnixListener::bind("/path/to/the/socket")?;
    let addr = listener.local_addr().expect("Couldn't get local address");
    Ok(())
}
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/listener.rs#L227).
