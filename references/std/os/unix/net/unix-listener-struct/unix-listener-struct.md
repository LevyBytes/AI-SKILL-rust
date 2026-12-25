# `std::os::unix::net::UnixListener` struct

`std::os::unix::net::UnixListener`.

```rust
pub struct UnixListener(/* private fields */);
```

Stable since 1.10.0.

A structure representing a Unix domain socket server.

## Examples

```rust,ignore
use std::thread;
use std::os::unix::net::{UnixStream, UnixListener};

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
impl AsRawFd for UnixListener
impl FromRawFd for UnixListener
impl IntoRawFd for UnixListener
impl AsFd for UnixListener
impl From<OwnedFd> for UnixListener
impl From<UnixListener> for OwnedFd
impl<'a> IntoIterator for &'a UnixListener
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/listener.rs#L41).
