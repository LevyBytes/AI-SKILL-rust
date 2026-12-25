# `OwnedFd`: conversions from Unix sockets and `ChildStdin`, and into `Stdio`

## `From<UnixDatagram>` for `OwnedFd`

```rust
impl From<UnixDatagram> for OwnedFd {
    fn from(unix_datagram: UnixDatagram) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`UnixDatagram`](../../unix/net/unix-datagram-struct/unix-datagram-struct.md)'s socket file descriptor.

## `From<UnixListener>` for `OwnedFd`

```rust
impl From<UnixListener> for OwnedFd {
    fn from(listener: UnixListener) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`UnixListener`](../../unix/net/unix-listener-struct/unix-listener-struct.md)'s socket file descriptor.

## `From<UnixStream>` for `OwnedFd`

```rust
impl From<UnixStream> for OwnedFd {
    fn from(unix_stream: UnixStream) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`UnixStream`](../../unix/net/unix-stream-struct/unix-stream-struct.md)'s socket file descriptor.

## `From<OwnedFd>` for `Stdio`

```rust
impl From<OwnedFd> for Stdio {
    fn from(fd: OwnedFd) -> Stdio;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a file descriptor and returns a [`Stdio`](../../../process/stdio-struct/stdio-struct.md)
that can attach a stream to it.

## `From<ChildStdin>` for `OwnedFd`

```rust
impl From<ChildStdin> for OwnedFd {
    fn from(child_stdin: ChildStdin) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`ChildStdin`](../../../process/child-stdin-struct.md)'s file descriptor.

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L1020), [`listener.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/listener.rs), [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs) and 1 more files.
