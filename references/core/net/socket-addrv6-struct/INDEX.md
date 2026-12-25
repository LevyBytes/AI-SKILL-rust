# `std::net::SocketAddrV6` struct and its methods

- Open when an endpoint is always IPv6, or its bracketed text form with scope and port must be parsed. [`std::net::SocketAddrV6` struct](socket-addrv6-struct.md).
- Open when an IPv6 endpoint is built from an address, port, flow information and scope ID. [`SocketAddrV6`: `new`](new.md).
- Open when the IPv6 host part of an endpoint is read or replaced. [`SocketAddrV6`: `ip` and `set_ip`](ip-and-set-ip.md).
- Open when the port of an IPv6 endpoint is read or replaced. [`SocketAddrV6`: `port` and `set_port`](port-and-set-port.md).
- Open when text such as `[2001:db8::1]:8080` is read from bytes. [`SocketAddrV6`: `parse_ascii`](parse-ascii.md).
- Open when traffic class and flow label bits are read or set. [`SocketAddrV6`: `flowinfo` and `set_flowinfo`](flowinfo-and-set-flowinfo.md).
- Open when the value of the C field `sin6_scope_id` is read or replaced. [`SocketAddrV6`: `scope_id` and `set_scope_id`](scope-id-and-set-scope-id.md).
- Open when an IPv6 endpoint must become the version-independent enum. [`From<SocketAddrV6>` for `SocketAddr`](from-into-socket-addr.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
