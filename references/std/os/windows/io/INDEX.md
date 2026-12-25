# `std::os::windows::io` module

- Open when choosing between the raw, borrowed and owned types in an API, or asking what I/O safety means on Windows. [`std::os::windows::io` module: raw, borrowed and owned handles and sockets](raw-borrowed-and-owned-handles.md).
- Open when code owns a Windows handle and must duplicate, convert or close it. [`std::os::windows::io::OwnedHandle` struct and its methods](owned-handle-struct/INDEX.md).
- Open when a handle is used for a limited lifetime without being closed, or a borrowed one must be duplicated with `try_clone_to_owned`. [`std::os::windows::io::BorrowedHandle` struct](borrowed-handle-struct.md).
- Open when a function should accept anything that holds an open Windows handle and borrow it safely. [`std::os::windows::io::AsHandle` trait](as-handle-trait.md).
- Open when passing a file's or process's handle to a Windows API without giving up ownership. [`std::os::windows::io::AsRawHandle` trait and the `RawHandle` type alias](as-raw-handle-trait.md).
- Open when a handle returned by a Windows API must become a `File` or other owning type. [`std::os::windows::io::FromRawHandle` trait](from-raw-handle-trait.md).
- Open when handing a handle over to code that will close it, so that Rust no longer does. [`std::os::windows::io::IntoRawHandle` trait](into-raw-handle-trait.md).
- Open when an FFI declaration covers a Windows API that returns null on failure, such as `CreateThread`. [`std::os::windows::io`: `HandleOrNull` and `NullHandleError`](handle-or-null-and-its-error.md).
- Open when an FFI declaration covers a Windows API that returns `INVALID_HANDLE_VALUE` on failure, such as `CreateFileW`. [`std::os::windows::io`: `HandleOrInvalid` and `InvalidHandleError`](handle-or-invalid-and-its-error.md).
- Open when code owns a Winsock socket that must close on drop, or converts it from or into a TCP or UDP type. [`std::os::windows::io::OwnedSocket` struct](owned-socket-struct.md).
- Open when a socket is used for a limited lifetime without being closed, or a borrowed one must be duplicated with `try_clone_to_owned`. [`std::os::windows::io::BorrowedSocket` struct](borrowed-socket-struct.md).
- Open when a function should accept anything that holds an open Winsock socket and borrow it safely. [`std::os::windows::io::AsSocket` trait](as-socket-trait.md).
- Open when passing a TCP or UDP socket to a Winsock call without giving up ownership. [`std::os::windows::io::AsRawSocket` trait and the `RawSocket` type alias](as-raw-socket-trait.md).
- Open when a socket from a Winsock call must become a `TcpStream` or other owning type. [`std::os::windows::io::FromRawSocket` trait](from-raw-socket-trait.md).
- Open when handing a socket over to code that will close it, so that Rust no longer does. [`std::os::windows::io::IntoRawSocket` trait](into-raw-socket-trait.md).
- Open when redirecting the process's own stdin, stdout or stderr to another handle on Windows. [`std::os::windows::io::StdioExt`: `set_handle`, `replace_handle` and `take_handle`](stdio-ext-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
