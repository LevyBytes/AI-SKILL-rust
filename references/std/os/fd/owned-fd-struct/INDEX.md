# `std::os::fd::OwnedFd` struct and its methods

- Open when code owns a Unix descriptor that must close on drop, or needs a second one for the same open file. [`std::os::fd::OwnedFd` struct and `try_clone`](owned-fd-struct.md).
- Open when taking the descriptor out of a `UnixStream`, `UnixListener` or `UnixDatagram`, or giving a descriptor to a child process as a standard stream. [`OwnedFd`: conversions from Unix sockets and `ChildStdin`, and into `Stdio`](conversions-with-unix-sockets.md).
- Open when a child's output pipe must become a plain descriptor, or a descriptor must become one of the pipe types. [`OwnedFd`: conversions with `ChildStdin`, `ChildStdout` and `ChildStderr`](conversions-with-child-pipes.md).
- Open when taking the descriptor out of a file or network socket, or turning a descriptor into a `File`. [`OwnedFd`: conversions with `File`, `TcpStream`, `TcpListener` and `UdpSocket`](conversions-with-files-and-ip-sockets.md).
- Open when a raw descriptor number must become an owned one and the safety conditions matter. [`OwnedFd`: `from_raw_fd`](from-raw-fd.md).
- Open when asking which types convert to and from an owned descriptor, such as `PidFd` or the pipe types. [Traits implemented by `OwnedFd`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
