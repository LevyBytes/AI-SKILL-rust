# `std::os::windows::net::UnixStream`: `take_error`

```rust
pub fn take_error(&self) -> Result<Option<Error>>
```

`impl UnixStream`. Nightly-only: `windows_unix_domain_sockets`.

Returns the value of the `SO_ERROR` option.

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixStream;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    if let Ok(Some(err)) = socket.take_error() {
        println!("Got error: {err:?}");
    }
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/stream.rs#L324).
