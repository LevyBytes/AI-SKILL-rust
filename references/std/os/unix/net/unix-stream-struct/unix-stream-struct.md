# `std::os::unix::net::UnixStream` struct

`std::os::unix::net::UnixStream`.

```rust
pub struct UnixStream(/* private fields */);
```

Stable since 1.10.0.

A Unix stream socket.

## Examples

```rust,ignore
use std::os::unix::net::UnixStream;
use std::io::prelude::*;

fn main() -> std::io::Result<()> {
    let mut stream = UnixStream::connect("/path/to/my/socket")?;
    stream.write_all(b"hello world")?;
    let mut response = String::new();
    stream.read_to_string(&mut response)?;
    println!("{response}");
    Ok(())
}
```

## `SOCK_CLOEXEC`

On platforms that support it, we pass the close-on-exec flag to atomically create the socket and
set it as CLOEXEC. On Linux, this was added in 2.6.27. See [`socket(2)`](https://www.man7.org/linux/man-pages/man2/socket.2.html#:~:text=SOCK_CLOEXEC) for more information.

## `SIGPIPE`

Writes to the underlying socket in `SOCK_STREAM` mode are made with `MSG_NOSIGNAL` flag.
This suppresses the emission of the  `SIGPIPE` signal when writing to disconnected socket.
In some cases getting a `SIGPIPE` would trigger process termination.

## Trait implementations

```rust
impl Debug for UnixStream
impl Read for UnixStream
impl<'a> Read for &'a UnixStream
impl Write for UnixStream
impl<'a> Write for &'a UnixStream
impl AsRawFd for UnixStream
impl FromRawFd for UnixStream
impl IntoRawFd for UnixStream
impl AsFd for UnixStream
impl From<UnixStream> for OwnedFd
impl From<OwnedFd> for UnixStream
impl UnixSocketExt for UnixStream
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L81).
