# `OwnedFd`: conversions with `File`, `TcpStream`, `TcpListener` and `UdpSocket`

## `From<File>` for `OwnedFd`

```rust
impl From<File> for OwnedFd {
    fn from(file: File) -> OwnedFd;
}
```

Stable since 1.63.0.

Takes ownership of a [`File`](../../../fs/file-struct/file-struct.md)'s underlying file descriptor.

## `From<OwnedFd>` for `File`

```rust
impl From<OwnedFd> for File {
    fn from(owned_fd: OwnedFd) -> Self;
}
```

Stable since 1.63.0.

Returns a [`File`](../../../fs/file-struct/file-struct.md) that takes ownership of the given
file descriptor.

## `From<TcpStream>` for `OwnedFd`

```rust
impl From<TcpStream> for OwnedFd {
    fn from(tcp_stream: TcpStream) -> OwnedFd;
}
```

Stable since 1.63.0.

Takes ownership of a [`TcpStream`](../../../net/tcp-stream-struct/tcp-stream-struct.md)'s socket file descriptor.

## `From<TcpListener>` for `OwnedFd`

```rust
impl From<TcpListener> for OwnedFd {
    fn from(tcp_listener: TcpListener) -> OwnedFd;
}
```

Stable since 1.63.0.

Takes ownership of a [`TcpListener`](../../../net/tcp-listener-struct/tcp-listener-struct.md)'s socket file descriptor.

## `From<UdpSocket>` for `OwnedFd`

```rust
impl From<UdpSocket> for OwnedFd {
    fn from(udp_socket: UdpSocket) -> OwnedFd;
}
```

Stable since 1.63.0.

Takes ownership of a [`UdpSocket`](../../../net/udp-socket-struct/udp-socket-struct.md)'s file descriptor.

Source: [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs#L329).
