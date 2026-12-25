# `TcpListener`: conversion into `OwnedSocket` and `OwnedFd`

## `From<TcpListener>` for `OwnedSocket`

```rust
impl From<TcpListener> for OwnedSocket {
    fn from(tcp_listener: TcpListener) -> OwnedSocket;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`TcpListener`](tcp-listener-struct.md)'s socket.

## `From<TcpListener>` for `OwnedFd`

```rust
impl From<TcpListener> for OwnedFd {
    fn from(tcp_listener: TcpListener) -> OwnedFd;
}
```

Stable since 1.63.0.

Takes ownership of a [`TcpListener`](tcp-listener-struct.md)'s socket file descriptor.

Source: [`socket.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/socket.rs#L339), [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs).
