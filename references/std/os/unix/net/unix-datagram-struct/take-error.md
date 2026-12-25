# `std::os::unix::net::UnixDatagram`: `take_error`

```rust
pub fn take_error(&self) -> Result<Option<Error>>
```

`impl UnixDatagram`. Stable since 1.10.0.

Returns the value of the `SO_ERROR` option.

## Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    if let Ok(Some(err)) = sock.take_error() {
        println!("Got error: {err:?}");
    }
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L900).
