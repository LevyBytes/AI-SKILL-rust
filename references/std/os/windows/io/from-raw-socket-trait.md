# `std::os::windows::io::FromRawSocket` trait

```rust
pub trait FromRawSocket
```

`std::os::windows::io::FromRawSocket`. Stable since 1.1.0.

Creates I/O objects from raw sockets.

## `from_raw_socket`

```rust
unsafe fn from_raw_socket(sock: RawSocket) -> Self
```

Required. Stable since 1.1.0.

Constructs a new I/O object from the specified raw socket.

This function is typically used to **consume ownership** of the socket
given, passing responsibility for closing the socket to the returned
object. When used in this way, the returned object
will take responsibility for closing it when the object goes out of
scope.

However, consuming ownership is not strictly required. Use a
`From<OwnedSocket>::from` implementation for an API which strictly
consumes ownership.

### Safety

The `socket` passed in must:

  - be an [owned socket](../../../io/io-safety.md#io-safety); in particular, it must be open.
  - be a socket that may be freed via [`closesocket`](https://docs.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-closesocket).

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/raw.rs#L194).
