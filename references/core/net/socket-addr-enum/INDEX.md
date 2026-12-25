# `std::net::SocketAddr` enum and its methods

- Open when a server or client needs one type for an IP address of either version and a port. [`std::net::SocketAddr` enum](socket-addr-enum.md).
- Open when an `IpAddr` and a port should become one endpoint. [`SocketAddr`: `new`](new.md).
- Open when the host part of an address of either IP version is read or replaced. [`SocketAddr`: `ip` and `set_ip`](ip-and-set-ip.md).
- Open when the port of an address of either IP version is read or replaced. [`SocketAddr`: `port` and `set_port`](port-and-set-port.md).
- Open when an endpoint such as `127.0.0.1:8080` or `[::1]:443` is read from bytes. [`SocketAddr`: `parse_ascii`](parse-ascii.md).
- Open when code branches on the IP version of an endpoint. [`SocketAddr`: `is_ipv4` and `is_ipv6`](is-ipv4-and-is-ipv6.md).
- Open when a client socket must bind to any local address in the same IP version as the remote peer. [`SocketAddr`: `unspecified_from`](unspecified-from.md).
- Open when an endpoint is built with `from` or `into` from a pair or a version-specific address. [`SocketAddr`: `From` a `SocketAddrV4`, `SocketAddrV6` or `(ip, port)` tuple](from-v4-v6-and-ip-port-tuples.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
