# `std::os::unix::net::UnixStream`: `take_error`

```rust
pub fn take_error(&self) -> Result<Option<Error>>
```

`impl UnixStream`. Stable since 1.10.0.

Returns the value of the `SO_ERROR` option.

## Examples

```rust,ignore
use std::os::unix::net::UnixStream;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    if let Ok(Some(err)) = socket.take_error() {
        println!("Got error: {err:?}");
    }
    Ok(())
}
```

## Platform specific

On Redox this always returns `None`.

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L477).
