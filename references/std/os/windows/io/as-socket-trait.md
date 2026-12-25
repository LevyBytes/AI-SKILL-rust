# `std::os::windows::io::AsSocket` trait

```rust
pub trait AsSocket
```

`std::os::windows::io::AsSocket`. Stable since 1.63.0.

A trait to borrow the socket from an underlying object.

## `as_socket`

```rust
fn as_socket(&self) -> BorrowedSocket<'_>
```

Required. Stable since 1.63.0.

Borrows the socket.

### Implementation for `Arc<T>`

```rust
impl<T: AsSocket> AsSocket for Arc<T>
```

Stable since 1.71.0. Available with `cfg(windows)`.

This impl allows implementing traits that require `AsSocket` on Arc.

```rust
# #[cfg(windows)] mod group_cfg {
# use std::os::windows::io::AsSocket;
use std::net::UdpSocket;
use std::sync::Arc;

trait MyTrait: AsSocket {}
impl MyTrait for Arc<UdpSocket> {}
impl MyTrait for Box<UdpSocket> {}
# }
```

Source: [`socket.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/socket.rs#L220).
