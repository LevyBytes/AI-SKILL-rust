# `std::os::windows::io::IntoRawSocket` trait

```rust
pub trait IntoRawSocket
```

`std::os::windows::io::IntoRawSocket`. Stable since 1.4.0.

A trait to express the ability to consume an object and acquire ownership of
its raw `SOCKET`.

## `into_raw_socket`

```rust
#[must_use = "losing the raw socket may leak resources"]
fn into_raw_socket(self) -> RawSocket
```

Required. Stable since 1.4.0.

Consumes this object, returning the raw underlying socket.

This function is typically used to **transfer ownership** of the underlying
socket to the caller. When used in this way, callers are then the unique
owners of the socket and must close it once it's no longer needed.

However, transferring ownership is not strictly required. Use a
`Into<OwnedSocket>::into` implementation for an API which strictly
transfers ownership.

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/raw.rs#L222).
