# `std::os::unix::net::UnixListener` struct and its methods

- Open when a first example of a Unix domain socket server on Unix is wanted. [`std::os::unix::net::UnixListener` struct](unix-listener-struct.md).
- Open when starting a Unix domain socket server on Unix at a path or a prepared `SocketAddr`. [`std::os::unix::net::UnixListener`: `bind` and `bind_addr`](bind-and-bind-addr.md).
- Open when a server on Unix waits for one client and needs its stream and address. [`std::os::unix::net::UnixListener`: `accept`](accept.md).
- Open when several threads on Unix should accept from one listening socket. [`std::os::unix::net::UnixListener`: `try_clone`](try-clone.md).
- Open when a server on Unix must report the address it listens on. [`std::os::unix::net::UnixListener`: `local_addr`](local-addr.md).
- Open when accepting clients on Unix must return at once with `WouldBlock` when none is waiting. [`std::os::unix::net::UnixListener`: `set_nonblocking`](set-nonblocking.md).
- Open when checking the pending `SO_ERROR` of a listening socket on Unix. [`std::os::unix::net::UnixListener`: `take_error`](take-error.md).
- Open when a server on Unix handles clients in a `for` loop, for example one thread per connection. [`std::os::unix::net::UnixListener`: `incoming`](incoming.md).
- Open when the listening socket's descriptor must be handed to other code as an owned value. [`std::os::unix::net::UnixListener`: conversion into `OwnedFd`](into-owned-fd.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
