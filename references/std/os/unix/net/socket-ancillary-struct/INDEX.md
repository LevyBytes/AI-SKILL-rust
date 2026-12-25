# `std::os::unix::net::SocketAncillary` struct and its methods

- Open when a complete example of receiving file descriptors over a Unix socket is wanted. [`std::os::unix::net::SocketAncillary` struct](socket-ancillary-struct.md).
- Open when preparing the byte buffer that will hold control messages before a send or receive. [`SocketAncillary`: `new`](new.md).
- Open when checking how much of the control message buffer is used. [`SocketAncillary`: `capacity`, `len` and `is_empty`](capacity-len-and-is-empty.md).
- Open when control messages have arrived and must be read, or the buffer may have been too small for them. [`SocketAncillary`: `messages` and `truncated`](messages-and-truncated.md).
- Open when queueing file descriptors or credentials to send to another process. [`SocketAncillary`: `add_fds` and `add_creds`](add-fds-and-add-creds.md).
- Open when one control message buffer is reused for several receives or sends. [`SocketAncillary`: `clear`](clear.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
