# `std::net::ToSocketAddrs` trait and its methods

- Open when asking which types `connect` and `bind` accept as an address, such as `("localhost", 80)` or `"localhost:80"`. [`std::net::ToSocketAddrs` trait](to-socket-addrs-trait.md).
- Open when a host name or `host:port` string must become a `SocketAddr`, or fails because the port is missing. [`ToSocketAddrs`: examples of resolving addresses and host names](address-resolution-examples.md).
- Open when implementing address resolution for a type, or asking whether the call blocks. [`ToSocketAddrs`: `to_socket_addrs` and `Iter`](to-socket-addrs-and-iter.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
