# `std::os::unix::net` module

- Open when only the module's path and purpose are wanted, not one of its types. [`std::os::unix::net` module](net-module.md).
- Open when a client or server on Unix exchanges bytes over a Unix domain socket. [`std::os::unix::net::UnixStream` struct and its methods](unix-stream-struct/INDEX.md).
- Open when a server on Unix accepts clients on a Unix domain socket. [`std::os::unix::net::UnixListener` struct and its methods](unix-listener-struct/INDEX.md).
- Open when single messages are sent between processes on one Unix machine. [`std::os::unix::net::UnixDatagram` struct and its methods](unix-datagram-struct/INDEX.md).
- Open when code on Unix creates or inspects the address of a Unix domain socket. [`std::os::unix::net::SocketAddr` struct and its methods](socket-addr-struct/INDEX.md).
- Open when descriptors or credentials travel over a Unix socket as control messages. [`std::os::unix::net::SocketAncillary` struct and its methods](socket-ancillary-struct/INDEX.md).
- Open when iterating over the control messages received on a Unix socket and taking out passed file descriptors or sender credentials. [`std::os::unix::net`: `Messages`, `AncillaryData`, `ScmRights`, `ScmCredentials` and `SocketCred`](control-message-types.md).
- Open when a received control message has a level or type that `std` does not know. [`std::os::unix::net::AncillaryError` enum](ancillary-error-enum.md).
- Open when naming or storing the iterator that `UnixListener::incoming` returns on Unix. [`std::os::unix::net::Incoming` struct](incoming-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
