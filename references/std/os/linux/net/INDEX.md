# `std::os::linux::net` module

- Open when only the module's path and purpose are wanted, not one of its traits. [`std::os::linux::net` module](net-module.md).
- Open when a Unix socket on Linux should live in the abstract namespace, without a file on disk. [`std::os::linux::net::SocketAddrExt`: `from_abstract_name` and `as_abstract_name`](socket-addr-ext-trait.md).
- Open when a Unix socket on Linux must receive the sender's credentials with `SO_PASSCRED`. [`std::os::linux::net::UnixSocketExt`: `passcred` and `set_passcred`](unix-socket-ext-trait.md).
- Open when a TCP connection on Linux should send acknowledgements eagerly instead of delaying them, or `TCP_QUICKACK` must be read. [`std::os::linux::net::TcpStreamExt`: `quickack` and `set_quickack`](tcp-stream-ext-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
