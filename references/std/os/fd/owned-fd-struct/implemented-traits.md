# Traits implemented by `OwnedFd`

## Operator traits

```rust
impl Drop for OwnedFd
```

## Conversion traits

```rust
impl From<OwnedFd> for PidFd
impl From<PidFd> for OwnedFd
impl From<UnixDatagram> for OwnedFd
impl From<OwnedFd> for UnixDatagram
impl From<OwnedFd> for UnixListener
impl From<UnixListener> for OwnedFd
impl From<UnixStream> for OwnedFd
impl From<OwnedFd> for UnixStream
impl From<OwnedFd> for Stdio
impl From<ChildStdin> for OwnedFd
impl From<OwnedFd> for ChildStdin
impl From<ChildStdout> for OwnedFd
impl From<OwnedFd> for ChildStdout
impl From<ChildStderr> for OwnedFd
impl From<OwnedFd> for ChildStderr
impl From<File> for OwnedFd
impl From<OwnedFd> for File
impl From<TcpStream> for OwnedFd
impl From<OwnedFd> for TcpStream
impl From<TcpListener> for OwnedFd
impl From<OwnedFd> for TcpListener
impl From<UdpSocket> for OwnedFd
impl From<OwnedFd> for UdpSocket
impl From<PipeReader> for OwnedFd
impl From<PipeWriter> for OwnedFd
impl From<OwnedFd> for PipeReader
impl From<OwnedFd> for PipeWriter
```

## Formatting and error traits

```rust
impl Debug for OwnedFd
```

## Other traits

```rust
impl AsRawFd for OwnedFd
impl IntoRawFd for OwnedFd
impl FromRawFd for OwnedFd
impl IsTerminal for OwnedFd
impl AsFd for OwnedFd
```

Source: [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs#L71).
