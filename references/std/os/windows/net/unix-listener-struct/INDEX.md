# `std::os::windows::net::UnixListener` struct and its methods

- Open when a first example of a Unix domain socket server on Windows is wanted, or asking from which Windows version it works. [`std::os::windows::net::UnixListener` struct](unix-listener-struct.md).
- Open when starting a Unix domain socket server on Windows at a path or a prepared `SocketAddr`. [`std::os::windows::net::UnixListener`: `bind` and `bind_addr`](bind-and-bind-addr.md).
- Open when a server on Windows waits for one client and needs its stream and address. [`std::os::windows::net::UnixListener`: `accept`](accept.md).
- Open when a server on Windows must report the address it listens on. [`std::os::windows::net::UnixListener`: `local_addr`](local-addr.md).
- Open when several threads on Windows should accept from one listening socket. [`std::os::windows::net::UnixListener`: `try_clone`](try-clone.md).
- Open when accepting clients on Windows must return at once with `WouldBlock` when none is waiting. [`std::os::windows::net::UnixListener`: `set_nonblocking`](set-nonblocking.md).
- Open when checking the pending `SO_ERROR` of a listening socket on Windows. [`std::os::windows::net::UnixListener`: `take_error`](take-error.md).
- Open when a server on Windows handles clients in a `for` loop, for example one thread per connection. [`std::os::windows::net::UnixListener`: `incoming`](incoming.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
