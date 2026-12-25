# `std::os::unix::net::UnixDatagram`: conversion into `OwnedFd`

```rust
impl From<UnixDatagram> for OwnedFd {
    fn from(unix_datagram: UnixDatagram) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`UnixDatagram`](unix-datagram-struct.md)'s socket file descriptor.

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L1020).
