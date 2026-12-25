# `TcpStream`: `connect` and `connect_timeout`

## `connect`

```rust
pub fn connect<A: ToSocketAddrs>(addr: A) -> Result<TcpStream>
```

`impl TcpStream`. Stable since 1.0.0.

Opens a TCP connection to a remote host.

`addr` is an address of the remote host. Anything which implements
[`ToSocketAddrs`](../to-socket-addrs-trait/to-socket-addrs-trait.md) trait can be supplied for the address; see this trait
documentation for concrete examples.

If `addr` yields multiple addresses, `connect` will be attempted with
each of the addresses until a connection is successful. If none of
the addresses result in a successful connection, the error returned from
the last connection attempt (the last address) is returned.

### Examples

Open a TCP connection to `127.0.0.1:8080`:

```rust,no_run
use std::net::TcpStream;

if let Ok(stream) = TcpStream::connect("127.0.0.1:8080") {
    println!("Connected to the server!");
} else {
    println!("Couldn't connect to server...");
}
```

Open a TCP connection to `127.0.0.1:8080`. If the connection fails, open
a TCP connection to `127.0.0.1:8081`:

```rust,no_run
use std::net::{SocketAddr, TcpStream};

let addrs = [
    SocketAddr::from(([127, 0, 0, 1], 8080)),
    SocketAddr::from(([127, 0, 0, 1], 8081)),
];
if let Ok(stream) = TcpStream::connect(&addrs[..]) {
    println!("Connected to the server!");
} else {
    println!("Couldn't connect to server...");
}
```

## `connect_timeout`

```rust
pub fn connect_timeout(addr: &SocketAddr, timeout: Duration) -> Result<TcpStream>
```

`impl TcpStream`. Stable since 1.21.0.

Opens a TCP connection to a remote host with a timeout.

Unlike `connect`, `connect_timeout` takes a single [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) since
timeout must be applied to individual addresses.

It is an error to pass a zero `Duration` to this function.

Unlike other methods on `TcpStream`, this does not correspond to a
single system call. It instead calls `connect` in nonblocking mode and
then uses an OS-specific mechanism to await the completion of the
connection request.

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L169).
