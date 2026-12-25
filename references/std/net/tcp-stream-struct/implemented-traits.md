# Traits implemented by `TcpStream`

## Conversion traits

```rust
impl From<TcpStream> for OwnedSocket
impl From<OwnedSocket> for TcpStream
impl From<TcpStream> for OwnedFd
impl From<OwnedFd> for TcpStream
```

## Formatting and error traits

```rust
impl Debug for TcpStream
```

## Other traits

```rust
impl Read for TcpStream
impl Write for TcpStream
impl Read for &TcpStream
impl Write for &TcpStream
impl AsRawSocket for TcpStream
impl FromRawSocket for TcpStream
impl IntoRawSocket for TcpStream
impl AsSocket for TcpStream
impl AsFd for TcpStream
impl AsRawFd for TcpStream
impl FromRawFd for TcpStream
impl IntoRawFd for TcpStream
impl TcpStreamExt for TcpStream
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L63).
