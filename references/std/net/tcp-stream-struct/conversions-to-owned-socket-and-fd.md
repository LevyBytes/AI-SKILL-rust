# `TcpStream`: conversion into `OwnedSocket` and `OwnedFd`

## `From<TcpStream>` for `OwnedSocket`

```rust
impl From<TcpStream> for OwnedSocket {
    fn from(tcp_stream: TcpStream) -> OwnedSocket;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`TcpStream`](tcp-stream-struct.md)'s socket.

## `From<TcpStream>` for `OwnedFd`

```rust
impl From<TcpStream> for OwnedFd {
    fn from(tcp_stream: TcpStream) -> OwnedFd;
}
```

Stable since 1.63.0.

Takes ownership of a [`TcpStream`](tcp-stream-struct.md)'s socket file descriptor.

Source: [`socket.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/socket.rs#L314), [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs).
