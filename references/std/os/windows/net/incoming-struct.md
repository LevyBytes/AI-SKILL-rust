# `std::os::windows::net::Incoming` struct

```rust
pub struct Incoming<'a> { /* private fields */ }
```

`std::os::windows::net::Incoming`. Nightly-only: `windows_unix_domain_sockets`.

An iterator over incoming connections to a [`UnixListener`](unix-listener-struct/unix-listener-struct.md).

It will never return [`None`](../../../../core/option/option-enum/option-enum.md).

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

## Trait implementations

```rust
impl<'a> Iterator for Incoming<'a>
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/listener.rs#L310).
