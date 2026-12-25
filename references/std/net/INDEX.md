# `std::net` module

- Open when choosing among the TCP, UDP and address types, or asking whether a child process inherits sockets. [`std::net` module](net-module.md).
- Open when a TCP client connects, or either end sets timeouts, options or closes the connection. [`std::net::TcpStream` struct and its methods](tcp-stream-struct/INDEX.md).
- Open when a TCP server listens on a port and accepts clients. [`std::net::TcpListener` struct and its methods](tcp-listener-struct/INDEX.md).
- Open when datagrams are sent, received, broadcast or multicast over UDP. [`std::net::UdpSocket` struct and its methods](udp-socket-struct/INDEX.md).
- Open when an address given as text, a tuple or a host name must become socket addresses. [`std::net::ToSocketAddrs` trait and its methods](to-socket-addrs-trait/INDEX.md).
- Open when an item of `std::net` is not listed here because `core` defines it, such as `std::net::IpAddr`, `std::net::SocketAddrV4` and `Ipv6MulticastScope`. [`core::net`](../../core/net/INDEX.md).
- Open when naming or storing the iterators over connections that a `TcpListener` accepts. [`std::net`: `Incoming` and `IntoIncoming` structs](incoming-and-into-incoming-structs.md).
- Open when choosing which half of a connection to close: `Read`, `Write` or `Both`. [`std::net::Shutdown` enum](shutdown-enum.md).
- Open when a program needs the name of the machine it runs on. [`std::net::hostname` function](hostname-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
