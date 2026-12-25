# `std::os::windows::io::AsRawSocket` trait and the `RawSocket` type alias

## `AsRawSocket` trait

```rust
pub trait AsRawSocket
```

`std::os::windows::io::AsRawSocket`. Stable since 1.0.0.

Extracts raw sockets.

### `as_raw_socket`

```rust
fn as_raw_socket(&self) -> RawSocket
```

Required. Stable since 1.0.0.

Extracts the raw socket.

This function is typically used to **borrow** an owned socket.
When used in this way, this method does **not** pass ownership of the
raw socket to the caller, and the socket is only guaranteed
to be valid while the original object has not yet been destroyed.

However, borrowing is not strictly required. See [`AsSocket::as_socket`](as-socket-trait.md#as_socket)
for an API which strictly borrows a socket.

## `RawSocket` type alias

```rust
pub type RawSocket = SOCKET;
```

`std::os::windows::io::RawSocket`. Stable since 1.0.0.

Raw SOCKETs.

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/raw.rs#L178).
