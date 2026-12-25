# `ToSocketAddrs`: examples of resolving addresses and host names

## Examples

Creating a [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) iterator that yields one item:

```rust
use std::net::{ToSocketAddrs, SocketAddr};

let addr = SocketAddr::from(([127, 0, 0, 1], 443));
let mut addrs_iter = addr.to_socket_addrs().unwrap();

assert_eq!(Some(addr), addrs_iter.next());
assert!(addrs_iter.next().is_none());
```

Creating a [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) iterator from a hostname:

```rust,no_run
use std::net::{SocketAddr, ToSocketAddrs};

// assuming 'localhost' resolves to 127.0.0.1
let mut addrs_iter = "localhost:443".to_socket_addrs().unwrap();
assert_eq!(addrs_iter.next(), Some(SocketAddr::from(([127, 0, 0, 1], 443))));
assert!(addrs_iter.next().is_none());

// assuming 'foo' does not resolve
assert!("foo:443".to_socket_addrs().is_err());
```

Creating a [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) iterator that yields multiple items:

```rust
use std::net::{SocketAddr, ToSocketAddrs};

let addr1 = SocketAddr::from(([0, 0, 0, 0], 80));
let addr2 = SocketAddr::from(([127, 0, 0, 1], 443));
let addrs = vec![addr1, addr2];

let mut addrs_iter = (&addrs[..]).to_socket_addrs().unwrap();

assert_eq!(Some(addr1), addrs_iter.next());
assert_eq!(Some(addr2), addrs_iter.next());
assert!(addrs_iter.next().is_none());
```

Attempting to create a [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) iterator from an improperly formatted
socket address `&str` (missing the port):

```rust
use std::io;
use std::net::ToSocketAddrs;

let err = "127.0.0.1".to_socket_addrs().unwrap_err();
assert_eq!(err.kind(), io::ErrorKind::InvalidInput);
```

[`TcpStream::connect`](../tcp-stream-struct/connect-and-connect-timeout.md#connect) is an example of a function that utilizes
`ToSocketAddrs` as a trait bound on its parameter in order to accept
different types:

```rust,no_run
use std::net::{TcpStream, Ipv4Addr};

let stream = TcpStream::connect(("127.0.0.1", 443));
// or
let stream = TcpStream::connect("127.0.0.1:443");
// or
let stream = TcpStream::connect((Ipv4Addr::new(127, 0, 0, 1), 443));
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/socket_addr.rs#L128).
