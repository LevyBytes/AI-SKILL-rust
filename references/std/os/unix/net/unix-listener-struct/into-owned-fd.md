# `std::os::unix::net::UnixListener`: conversion into `OwnedFd`

```rust
impl From<UnixListener> for OwnedFd {
    fn from(listener: UnixListener) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`UnixListener`](unix-listener-struct.md)'s socket file descriptor.

Source: [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/listener.rs#L360).
