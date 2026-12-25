# `std::os::windows::io::OwnedSocket` struct

```rust
#[repr(transparent)]
pub struct OwnedSocket { /* private fields */ }
```

`std::os::windows::io::OwnedSocket`. Stable since 1.63.0.

An owned socket.

This closes the socket on drop.

This uses `repr(transparent)` and has the representation of a host socket,
so it can be used in FFI in places where a socket is passed as a consumed
argument or returned as an owned value, and it never has the value
`INVALID_SOCKET`.

## `try_clone`

```rust
pub fn try_clone(&self) -> Result<Self>
```

`impl OwnedSocket`. Stable since 1.63.0.

Creates a new `OwnedSocket` instance that shares the same underlying
object as the existing `OwnedSocket` instance.

## `From<TcpStream>` for `OwnedSocket`

```rust
impl From<TcpStream> for OwnedSocket {
    fn from(tcp_stream: TcpStream) -> OwnedSocket;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`TcpStream`](../../../net/tcp-stream-struct/tcp-stream-struct.md)'s socket.

## `From<TcpListener>` for `OwnedSocket`

```rust
impl From<TcpListener> for OwnedSocket {
    fn from(tcp_listener: TcpListener) -> OwnedSocket;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`TcpListener`](../../../net/tcp-listener-struct/tcp-listener-struct.md)'s socket.

## `From<UdpSocket>` for `OwnedSocket`

```rust
impl From<UdpSocket> for OwnedSocket {
    fn from(udp_socket: UdpSocket) -> OwnedSocket;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`UdpSocket`](../../../net/udp-socket-struct/udp-socket-struct.md)'s underlying socket.

## Trait implementations

```rust
impl AsRawSocket for OwnedSocket
impl IntoRawSocket for OwnedSocket
impl FromRawSocket for OwnedSocket
impl Drop for OwnedSocket
impl Debug for OwnedSocket
impl AsSocket for OwnedSocket
impl From<TcpStream> for OwnedSocket
impl From<OwnedSocket> for TcpStream
impl From<TcpListener> for OwnedSocket
impl From<OwnedSocket> for TcpListener
impl From<UdpSocket> for OwnedSocket
impl From<OwnedSocket> for UdpSocket
```

Source: [`socket.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/socket.rs#L49).
