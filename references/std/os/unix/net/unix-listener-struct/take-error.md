# `std::os::unix::net::UnixListener`: `take_error`

```rust
pub fn take_error(&self) -> Result<Option<Error>>
```

`impl UnixListener`. Stable since 1.10.0.

Returns the value of the `SO_ERROR` option.

## Examples

```rust,ignore
use std::os::unix::net::UnixListener;

fn main() -> std::io::Result<()> {
    let listener = UnixListener::bind("/tmp/sock")?;

    if let Ok(Some(err)) = listener.take_error() {
        println!("Got error: {err:?}");
    }
    Ok(())
}
```

## Platform specific

On Redox this always returns `None`.

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/listener.rs#L277).
