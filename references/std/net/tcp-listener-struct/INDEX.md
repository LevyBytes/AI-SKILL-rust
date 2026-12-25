# `std::net::TcpListener` struct and its methods

- Open when a first example of a TCP server is wanted, from `bind` to handling each client. [`std::net::TcpListener` struct](tcp-listener-struct.md).
- Open when starting a TCP server on a port, letting the system pick a free one, or trying several addresses. [`TcpListener`: `bind`](bind.md).
- Open when a server bound to port 0 must find out which port it got. [`TcpListener`: `local_addr`](local-addr.md).
- Open when several threads should accept from one listening socket. [`TcpListener`: `try_clone`](try-clone.md).
- Open when a server waits for one client and needs its stream and address. [`TcpListener`: `accept`](accept.md).
- Open when a server handles clients in a `for` loop, borrowing or consuming the listener. [`TcpListener`: `incoming` and `into_incoming`](incoming-and-into-incoming.md).
- Open when the number of network hops for packets of a listening socket must be limited or read. [`TcpListener`: `ttl` and `set_ttl`](ttl-and-set-ttl.md).
- Open when old code calls these deprecated methods for `IPV6_V6ONLY`, which only works before the socket is bound. [`TcpListener`: `only_v6` and `set_only_v6`](only-v6-and-set-only-v6.md).
- Open when checking the pending `SO_ERROR` of a listening socket. [`TcpListener`: `take_error`](take-error.md).
- Open when accepting must return at once with `WouldBlock` when no client is waiting. [`TcpListener`: `set_nonblocking`](set-nonblocking.md).
- Open when the listening socket must be handed to other code as an owned handle or descriptor. [`TcpListener`: conversion into `OwnedSocket` and `OwnedFd`](conversions-to-owned-socket-and-fd.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
