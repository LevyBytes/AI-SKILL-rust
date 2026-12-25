# `UdpSocket`: conversion into `OwnedSocket` and `OwnedFd`

## `From<UdpSocket>` for `OwnedSocket`

```rust
impl From<UdpSocket> for OwnedSocket {
    fn from(udp_socket: UdpSocket) -> OwnedSocket;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`UdpSocket`](udp-socket-struct.md)'s underlying socket.

## `From<UdpSocket>` for `OwnedFd`

```rust
impl From<UdpSocket> for OwnedFd {
    fn from(udp_socket: UdpSocket) -> OwnedFd;
}
```

Stable since 1.63.0.

Takes ownership of a [`UdpSocket`](udp-socket-struct.md)'s file descriptor.

Source: [`socket.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/socket.rs#L364), [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs).
