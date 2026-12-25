# `std::os::windows::net::UnixListener`: `incoming`

```rust
pub fn incoming(&self) -> Incoming<'_>
```

`impl UnixListener`. Nightly-only: `windows_unix_domain_sockets`.

Returns an iterator over incoming connections.

The iterator will never return [`None`](../../../../../core/option/option-enum/option-enum.md) and will also not yield the
peer's [`SocketAddr`](../socket-addr-struct/socket-addr-struct.md) structure.

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::thread;
use std::os::windows::net::{UnixStream, UnixListener};

fn handle_client(stream: UnixStream) {
    // ...
}

fn main() -> std::io::Result<()> {
    let listener = UnixListener::bind("/path/to/the/socket")?;

    for stream in listener.incoming() {
        match stream {
            Ok(stream) => {
                thread::spawn(|| handle_client(stream));
            }
            Err(err) => {
                break;
            }
        }
    }
    Ok(())
}
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/listener.rs#L273).
