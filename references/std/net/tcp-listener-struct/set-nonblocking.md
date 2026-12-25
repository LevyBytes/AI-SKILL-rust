# `TcpListener`: `set_nonblocking`

```rust
pub fn set_nonblocking(&self, nonblocking: bool) -> Result<()>
```

`impl TcpListener`. Stable since 1.9.0.

Moves this TCP stream into or out of nonblocking mode.

This will result in the `accept` operation becoming nonblocking,
i.e., immediately returning from their calls. If the IO operation is
successful, `Ok` is returned and no further action is required. If the
IO operation could not be completed and needs to be retried, an error
with kind [`io::ErrorKind::WouldBlock`](../../../core/io/error-kind-enum/error-kind-enum.md) is returned.

On most Unix platforms, calling this method corresponds to calling `ioctl`
`FIONBIO`. On Windows, calling this method corresponds to calling
`ioctlsocket` `FIONBIO`.

## Examples

Bind a TCP listener to an address, listen for connections, and read
bytes in nonblocking mode:

```rust,no_run
use std::io;
use std::net::TcpListener;

let listener = TcpListener::bind("127.0.0.1:7878").unwrap();
listener.set_nonblocking(true).expect("set_nonblocking should succeed");

# fn wait_for_fd() { unimplemented!() }
# fn handle_connection(stream: std::net::TcpStream) { unimplemented!() }
for stream in listener.incoming() {
    match stream {
        Ok(s) => {
            // do something with the TcpStream
            handle_connection(s);
        }
        Err(ref e) if e.kind() == io::ErrorKind::WouldBlock => {
            // wait until network socket is ready, typically implemented
            // via platform-specific APIs such as epoll or IOCP
            wait_for_fd();
            continue;
        }
        Err(e) => panic!("encountered IO error: {e}"),
    }
}
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L1111).
