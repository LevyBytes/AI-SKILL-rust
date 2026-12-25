# `std::os::windows::net::UnixListener`: `take_error`

```rust
pub fn take_error(&self) -> Result<Option<Error>>
```

`impl UnixListener`. Nightly-only: `windows_unix_domain_sockets`.

Returns the value of the `SO_ERROR` option.

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixListener;

fn main() -> std::io::Result<()> {
    let listener = UnixListener::bind("/tmp/sock")?;

    if let Ok(Some(err)) = listener.take_error() {
        println!("Got error: {err:?}");
    }
    Ok(())
}
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/listener.rs#L236).
