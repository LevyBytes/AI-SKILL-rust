# `std::os::unix::net::UnixStream`: conversion into `OwnedFd`

```rust
impl From<UnixStream> for OwnedFd {
    fn from(unix_stream: UnixStream) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`UnixStream`](unix-stream-struct.md)'s socket file descriptor.

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L749).
