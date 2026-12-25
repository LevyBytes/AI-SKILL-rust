# `UdpSocket`: `set_nonblocking`

```rust
pub fn set_nonblocking(&self, nonblocking: bool) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Moves this UDP socket into or out of nonblocking mode.

This will result in `recv`, `recv_from`, `send`, and `send_to` system
operations becoming nonblocking, i.e., immediately returning from their
calls. If the IO operation is successful, `Ok` is returned and no
further action is required. If the IO operation could not be completed
and needs to be retried, an error with kind
[`io::ErrorKind::WouldBlock`](../../../core/io/error-kind-enum/error-kind-enum.md) is returned.

On most Unix platforms, calling this method corresponds to calling `ioctl`
`FIONBIO`. On Windows, calling this method corresponds to calling
`ioctlsocket` `FIONBIO`.

## Examples

Creates a UDP socket bound to `127.0.0.1:7878` and read bytes in
nonblocking mode:

```rust,no_run
use std::io;
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:7878").unwrap();
socket.set_nonblocking(true).unwrap();

# fn wait_for_fd() { unimplemented!() }
let mut buf = [0; 10];
let (num_bytes_read, _) = loop {
    match socket.recv_from(&mut buf) {
        Ok(n) => break n,
        Err(ref e) if e.kind() == io::ErrorKind::WouldBlock => {
            // wait until network socket is ready, typically implemented
            // via platform-specific APIs such as epoll or IOCP
            wait_for_fd();
        }
        Err(e) => panic!("encountered IO error: {e}"),
    }
};
println!("bytes: {:?}", &buf[..num_bytes_read]);
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L825).
