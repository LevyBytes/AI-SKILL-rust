# `std::os::windows::net::UnixStream` struct and its methods

- Open when a first example of a Unix domain socket client on Windows is wanted, or asking from which Windows version it works. [`std::os::windows::net::UnixStream` struct](unix-stream-struct.md).
- Open when a client on Windows opens a connection to a Unix domain socket by path or by `SocketAddr`. [`std::os::windows::net::UnixStream`: `connect` and `connect_addr`](connect-and-connect-addr.md).
- Open when code on Windows must know the address of either end of a connection. [`std::os::windows::net::UnixStream`: `local_addr` and `peer_addr`](local-addr-and-peer-addr.md).
- Open when a read from a connection on Windows must not wait forever for data. [`std::os::windows::net::UnixStream`: `read_timeout` and `set_read_timeout`](read-timeout-and-set-read-timeout.md).
- Open when reads and writes on a connection on Windows must return at once instead of blocking. [`std::os::windows::net::UnixStream`: `set_nonblocking`](set-nonblocking.md).
- Open when a write to a connection on Windows must not block forever. [`std::os::windows::net::UnixStream`: `write_timeout` and `set_write_timeout`](write-timeout-and-set-write-timeout.md).
- Open when one end on Windows should signal that it has finished sending or reading while the socket stays open. [`std::os::windows::net::UnixStream`: `shutdown`](shutdown.md).
- Open when checking the pending `SO_ERROR` of a connection on Windows. [`std::os::windows::net::UnixStream`: `take_error`](take-error.md).
- Open when one thread on Windows reads from a connection while another writes to it. [`std::os::windows::net::UnixStream`: `try_clone`](try-clone.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
