# `std::net::TcpStream` struct and its methods

- Open when a first example of a TCP client is wanted, or asking why a write to a closed connection raises no `SIGPIPE`. [`std::net::TcpStream` struct](tcp-stream-struct.md).
- Open when a client opens a connection to a host and port, and must not wait too long for a dead server. [`TcpStream`: `connect` and `connect_timeout`](connect-and-connect-timeout.md).
- Open when a server must log who connected, or the address of either end is needed. [`TcpStream`: `local_addr` and `peer_addr`](local-addr-and-peer-addr.md).
- Open when one side should signal that it has finished sending while it still reads the reply. [`TcpStream`: `shutdown`](shutdown.md).
- Open when one thread reads from a connection while another writes to it. [`TcpStream`: `try_clone`](try-clone.md).
- Open when a read must not wait forever for a silent peer. [`TcpStream`: `read_timeout` and `set_read_timeout`](read-timeout-and-set-read-timeout.md).
- Open when a write must not block forever. [`TcpStream`: `write_timeout` and `set_write_timeout`](write-timeout-and-set-write-timeout.md).
- Open when looking at received bytes of a TCP connection without taking them out of the stream. [`TcpStream`: `peek`](peek.md).
- Open when closing a connection should wait for unsent data up to a time limit, through `SO_LINGER`. [`TcpStream`: `linger` and `set_linger`](linger-and-set-linger.md).
- Open when a long idle connection must notice that the peer is gone, through `SO_KEEPALIVE`. [`TcpStream`: `keepalive` and `set_keepalive`](keepalive-and-set-keepalive.md).
- Open when small messages arrive late and Nagle's algorithm should be turned off with `TCP_NODELAY`. [`TcpStream`: `nodelay` and `set_nodelay`](nodelay-and-set-nodelay.md).
- Open when the number of network hops for packets of a connection must be limited or read. [`TcpStream`: `ttl` and `set_ttl`](ttl-and-set-ttl.md).
- Open when checking the pending `SO_ERROR` of a connection. [`TcpStream`: `take_error`](take-error.md).
- Open when reads and writes must return at once with `WouldBlock` instead of blocking, for example with `epoll`. [`TcpStream`: `set_nonblocking`](set-nonblocking.md).
- Open when the connection must be handed to other code as an owned handle or descriptor. [`TcpStream`: conversion into `OwnedSocket` and `OwnedFd`](conversions-to-owned-socket-and-fd.md).
- Open when asking whether `&TcpStream` can read and write, or a bound such as `AsFd` or `AsSocket` depends on this type. [Traits implemented by `TcpStream`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
