# `std::os::windows::net::UnixListener` struct

`std::os::windows::net::UnixListener`.

```rust
pub struct UnixListener(/* private fields */);
```

Nightly-only: `windows_unix_domain_sockets`.

A structure representing a Unix domain socket server.

Under Windows, it will only work starting from Windows 10 17063.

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

    // accept connections and process them, spawning a new thread for each one
    for stream in listener.incoming() {
        match stream {
            Ok(stream) => {
                /* connection succeeded */
                thread::spawn(|| handle_client(stream));
            }
            Err(err) => {
                /* connection failed */
                break;
            }
        }
    }
    Ok(())
}
```

## Trait implementations

```rust
impl Debug for UnixListener
impl AsRawSocket for UnixListener
impl FromRawSocket for UnixListener
impl IntoRawSocket for UnixListener
impl<'a> IntoIterator for &'a UnixListener
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/listener.rs#L48).
