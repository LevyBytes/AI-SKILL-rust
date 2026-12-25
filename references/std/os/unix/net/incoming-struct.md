# `std::os::unix::net::Incoming` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Incoming<'a> { /* private fields */ }
```

`std::os::unix::net::Incoming`. Stable since 1.10.0.

An iterator over incoming connections to a [`UnixListener`](unix-listener-struct/unix-listener-struct.md).

It will never return [`None`](../../../../core/option/option-enum/option-enum.md).

## Examples

```rust,ignore
use std::thread;
use std::os::unix::net::{UnixStream, UnixListener};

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
impl<'a> Debug for Incoming<'a>
impl<'a> Iterator for Incoming<'a>
```

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/listener.rs#L412).
