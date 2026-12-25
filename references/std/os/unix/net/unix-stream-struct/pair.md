# `std::os::unix::net::UnixStream`: `pair`

```rust
pub fn pair() -> Result<(UnixStream, UnixStream)>
```

`impl UnixStream`. Stable since 1.10.0.

Creates an unnamed pair of connected sockets.

Returns two `UnixStream`s which are connected to each other.

## Examples

```rust,ignore
use std::os::unix::net::UnixStream;

let (sock1, sock2) = match UnixStream::pair() {
    Ok((sock1, sock2)) => (sock1, sock2),
    Err(e) => {
        println!("Couldn't create a pair of sockets: {e:?}");
        return
    }
};
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L182).
