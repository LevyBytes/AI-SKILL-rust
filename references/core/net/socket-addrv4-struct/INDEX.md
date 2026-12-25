# `std::net::SocketAddrV4` struct and its methods

- Open when an endpoint is always IPv4, or its `ip:port` text form must be parsed. [`std::net::SocketAddrV4` struct](socket-addrv4-struct.md).
- Open when an `Ipv4Addr` and a port should become one endpoint. [`SocketAddrV4`: `new`](new.md).
- Open when the IPv4 host part of an endpoint is read or replaced. [`SocketAddrV4`: `ip` and `set_ip`](ip-and-set-ip.md).
- Open when the port of an IPv4 endpoint is read or replaced. [`SocketAddrV4`: `port` and `set_port`](port-and-set-port.md).
- Open when text such as `127.0.0.1:8080` is read from bytes. [`SocketAddrV4`: `parse_ascii`](parse-ascii.md).
- Open when an IPv4 endpoint must become the version-independent enum. [`From<SocketAddrV4>` for `SocketAddr`](from-into-socket-addr.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
