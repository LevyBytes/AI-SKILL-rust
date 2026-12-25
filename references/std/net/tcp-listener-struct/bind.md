# `TcpListener`: `bind`

```rust
pub fn bind<A: ToSocketAddrs>(addr: A) -> Result<TcpListener>
```

`impl TcpListener`. Stable since 1.0.0.

Creates a new `TcpListener` which will be bound to the specified
address.

The returned listener is ready for accepting connections.

Binding with a port number of 0 will request that the OS assigns a port
to this listener. The port allocated can be queried via the
[`TcpListener::local_addr`](local-addr.md) method.

The address type can be any implementor of [`ToSocketAddrs`](../to-socket-addrs-trait/to-socket-addrs-trait.md) trait. See
its documentation for concrete examples.

If `addr` yields multiple addresses, `bind` will be attempted with
each of the addresses until one succeeds and returns the listener. If
none of the addresses succeed in creating a listener, the error returned
from the last attempt (the last address) is returned.

## Examples

Creates a TCP listener bound to `127.0.0.1:80`:

```rust,no_run
use std::net::TcpListener;

let listener = TcpListener::bind("127.0.0.1:80").unwrap();
```

Creates a TCP listener bound to `127.0.0.1:80`. If that fails, create a
TCP listener bound to `127.0.0.1:443`:

```rust,no_run
use std::net::{SocketAddr, TcpListener};

let addrs = [
    SocketAddr::from(([127, 0, 0, 1], 80)),
    SocketAddr::from(([127, 0, 0, 1], 443)),
];
let listener = TcpListener::bind(&addrs[..]).unwrap();
```

Creates a TCP listener bound to a port assigned by the operating system
at `127.0.0.1`.

```rust,no_run
use std::net::TcpListener;

let socket = TcpListener::bind("127.0.0.1:0").unwrap();
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L835).
