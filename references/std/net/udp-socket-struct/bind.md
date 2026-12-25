# `UdpSocket`: `bind`

```rust
pub fn bind<A: ToSocketAddrs>(addr: A) -> Result<UdpSocket>
```

`impl UdpSocket`. Stable since 1.0.0.

Creates a UDP socket from the given address.

The address type can be any implementor of [`ToSocketAddrs`](../to-socket-addrs-trait/to-socket-addrs-trait.md) trait. See
its documentation for concrete examples.

If `addr` yields multiple addresses, `bind` will be attempted with
each of the addresses until one succeeds and returns the socket. If none
of the addresses succeed in creating a socket, the error returned from
the last attempt (the last address) is returned.

## Examples

Creates a UDP socket bound to `127.0.0.1:3400`:

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:3400").expect("bind should succeed");
```

Creates a UDP socket bound to `127.0.0.1:3400`. If the socket cannot be
bound to that address, create a UDP socket bound to `127.0.0.1:3401`:

```rust,no_run
use std::net::{SocketAddr, UdpSocket};

let addrs = [
    SocketAddr::from(([127, 0, 0, 1], 3400)),
    SocketAddr::from(([127, 0, 0, 1], 3401)),
];
let socket = UdpSocket::bind(&addrs[..]).expect("bind should succeed");
```

Creates a UDP socket bound to a port assigned by the operating system
at `127.0.0.1`.

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:0").unwrap();
```

Note that `bind` declares the scope of your network connection.
You can only receive datagrams from and send datagrams to
participants in that view of the network.
For instance, binding to a loopback address as in the example
above will prevent you from sending datagrams to another device
in your local network.

In order to limit your view of the network the least, `bind` to
[`Ipv4Addr::UNSPECIFIED`](../../../core/net/ipv4-addr-struct/unspecified-and-is-unspecified.md) or [`Ipv6Addr::UNSPECIFIED`](../../../core/net/ipv6-addr-struct/unspecified-and-is-unspecified.md).

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L122).
