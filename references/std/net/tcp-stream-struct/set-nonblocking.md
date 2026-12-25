# `TcpStream`: `set_nonblocking`

```rust
pub fn set_nonblocking(&self, nonblocking: bool) -> Result<()>
```

`impl TcpStream`. Stable since 1.9.0.

Moves this TCP stream into or out of nonblocking mode.

This will result in `read`, `write`, `recv` and `send` system operations
becoming nonblocking, i.e., immediately returning from their calls.
If the IO operation is successful, `Ok` is returned and no further
action is required. If the IO operation could not be completed and needs
to be retried, an error with kind [`io::ErrorKind::WouldBlock`](../../../core/io/error-kind-enum/error-kind-enum.md) is
returned.

On most Unix platforms, calling this method corresponds to calling `ioctl`
`FIONBIO`. On Windows, calling this method corresponds to calling
`ioctlsocket` `FIONBIO`.

## Examples

Reading bytes from a TCP stream in non-blocking mode:

```rust,no_run
use std::io::{self, Read};
use std::net::TcpStream;

let mut stream = TcpStream::connect("127.0.0.1:7878")
    .expect("Couldn't connect to the server...");
stream.set_nonblocking(true).expect("set_nonblocking should succeed");

# fn wait_for_fd() { unimplemented!() }
let mut buf = vec![];
loop {
    match stream.read_to_end(&mut buf) {
        Ok(_) => break,
        Err(ref e) if e.kind() == io::ErrorKind::WouldBlock => {
            // wait until network socket is ready, typically implemented
            // via platform-specific APIs such as epoll or IOCP
            wait_for_fd();
        }
        Err(e) => panic!("encountered IO error: {e}"),
    };
};
println!("bytes: {buf:?}");
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L669).
