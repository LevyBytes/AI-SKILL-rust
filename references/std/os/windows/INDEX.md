# `std::os::windows` module

- Open when deciding what to import for Windows-only extension methods such as `as_raw_handle`. [`std::os::windows` module, its `prelude` and `thread`](module-prelude-and-thread.md).
- Open when files on Windows need attributes, sharing modes, symbolic links, junctions or reads at an offset. [`std::os::windows::fs` module](fs/INDEX.md).
- Open when a process on Windows needs creation flags, a hidden window, startup attributes or raw exit codes. [`std::os::windows::process` module](process/INDEX.md).
- Open when OS strings on Windows must be converted from or to UTF-16. [`std::os::windows::ffi` module](ffi/INDEX.md).
- Open when Windows code passes handles or sockets around as owned, borrowed or raw values. [`std::os::windows::io` module](io/INDEX.md).
- Open when a Windows program uses Unix domain sockets through `UnixListener`, `UnixStream` and their `SocketAddr`. [`std::os::windows::net` module](net/INDEX.md).
- Open when a Windows API declaration needs the pointer or integer type behind a handle or socket. [`std::os::windows::raw`: `HANDLE` and `SOCKET`](handle-and-socket-types.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
