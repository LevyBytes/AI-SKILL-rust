# `std::os::unix::net::UnixStream` struct and its methods

- Open when a first example of a Unix domain socket client on Unix is wanted, or asking about `SIGPIPE` and close-on-exec. [`std::os::unix::net::UnixStream` struct](unix-stream-struct.md).
- Open when a client on Unix opens a connection to a Unix domain socket by path or by `SocketAddr`. [`std::os::unix::net::UnixStream`: `connect` and `connect_addr`](connect-and-connect-addr.md).
- Open when two threads, or a parent and child process, need a connected two-way channel without a socket file. [`std::os::unix::net::UnixStream`: `pair`](pair.md).
- Open when one thread on Unix reads from a connection while another writes to it. [`std::os::unix::net::UnixStream`: `try_clone`](try-clone.md).
- Open when code on Unix must know the address of either end of a connection. [`std::os::unix::net::UnixStream`: `local_addr` and `peer_addr`](local-addr-and-peer-addr.md).
- Open when a read from a connection on Unix must not wait forever for data. [`std::os::unix::net::UnixStream`: `read_timeout` and `set_read_timeout`](read-timeout-and-set-read-timeout.md).
- Open when a write to a connection on Unix must not block forever. [`std::os::unix::net::UnixStream`: `write_timeout` and `set_write_timeout`](write-timeout-and-set-write-timeout.md).
- Open when reads and writes on a connection on Unix must return at once instead of blocking. [`std::os::unix::net::UnixStream`: `set_nonblocking`](set-nonblocking.md).
- Open when packets of a stream socket need a mark for network filtering rules. [`std::os::unix::net::UnixStream`: `set_mark`](set-mark.md).
- Open when checking the pending `SO_ERROR` of a connection on Unix. [`std::os::unix::net::UnixStream`: `take_error`](take-error.md).
- Open when one end on Unix should signal that it has finished sending or reading while the socket stays open. [`std::os::unix::net::UnixStream`: `shutdown`](shutdown.md).
- Open when looking at received bytes without taking them out of the stream. [`std::os::unix::net::UnixStream`: `peek`](peek.md).
- Open when receiving file descriptors or credentials that another process sent over a stream. [`std::os::unix::net::UnixStream`: `recv_vectored_with_ancillary`](recv-vectored-with-ancillary.md).
- Open when passing open file descriptors or credentials to another process over a stream. [`std::os::unix::net::UnixStream`: `send_vectored_with_ancillary`](send-vectored-with-ancillary.md).
- Open when the connection's descriptor must be handed to other code as an owned value. [`std::os::unix::net::UnixStream`: conversion into `OwnedFd`](into-owned-fd.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
