# `std::os::fd::AsFd` trait

```rust
pub trait AsFd
```

`std::os::fd::AsFd`, also `std::os::unix::io::AsFd`, `std::os::wasi::io::AsFd`. Stable since 1.63.0.

A trait to borrow the file descriptor from an underlying object.

This is only available on unix platforms and must be imported in order to
call the method. Windows platforms have a corresponding `AsHandle` and
`AsSocket` set of traits.

## `as_fd`

```rust
fn as_fd(&self) -> BorrowedFd<'_>
```

Required. Stable since 1.63.0.

Borrows the file descriptor.

### Example

```rust,no_run
use std::fs::File;
# use std::io;
# #[cfg(any(unix, target_os = "wasi"))]
# use std::os::fd::{AsFd, BorrowedFd};

let mut f = File::open("foo.txt")?;
# #[cfg(any(unix, target_os = "wasi"))]
let borrowed_fd: BorrowedFd<'_> = f.as_fd();
# Ok::<(), io::Error>(())
```

### Implementation for `Arc<T>`

```rust
impl<T: AsFd + ?Sized> AsFd for Arc<T>
```

Stable since 1.64.0.

This impl allows implementing traits that require `AsFd` on Arc.

```rust
# #[cfg(any(unix, target_os = "wasi"))] mod group_cfg {
# #[cfg(target_os = "wasi")]
# use std::os::wasi::io::AsFd;
# #[cfg(unix)]
# use std::os::unix::io::AsFd;
use std::net::UdpSocket;
use std::sync::Arc;

trait MyTrait: AsFd {}
impl MyTrait for Arc<UdpSocket> {}
impl MyTrait for Box<UdpSocket> {}
# }
```

Source: [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs#L263).
