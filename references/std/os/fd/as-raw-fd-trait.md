# `std::os::fd::AsRawFd` trait and the `RawFd` type alias

## `AsRawFd` trait

```rust
pub trait AsRawFd
```

`std::os::fd::AsRawFd`, also `std::os::unix::io::AsRawFd`, `std::os::wasi::io::AsRawFd`. Stable since 1.0.0.

A trait to extract the raw file descriptor from an underlying object.

This is only available on unix and WASI platforms and must be imported in
order to call the method. Windows platforms have a corresponding
`AsRawHandle` and `AsRawSocket` set of traits.

### `as_raw_fd`

```rust
fn as_raw_fd(&self) -> RawFd
```

Required. Stable since 1.0.0.

Extracts the raw file descriptor.

This function is typically used to **borrow** an owned file descriptor.
When used in this way, this method does **not** pass ownership of the
raw file descriptor to the caller, and the file descriptor is only
guaranteed to be valid while the original object has not yet been
destroyed.

However, borrowing is not strictly required. See [`AsFd::as_fd`](as-fd-trait.md#as_fd)
for an API which strictly borrows a file descriptor.

#### Example

```rust,no_run
use std::fs::File;
# use std::io;
#[cfg(any(unix, target_os = "wasi"))]
use std::os::fd::{AsRawFd, RawFd};

let mut f = File::open("foo.txt")?;
// Note that `raw_fd` is only valid as long as `f` exists.
#[cfg(any(unix, target_os = "wasi"))]
let raw_fd: RawFd = f.as_raw_fd();
# Ok::<(), io::Error>(())
```

#### Implementation for `Arc<T>`

```rust
impl<T: AsRawFd> AsRawFd for Arc<T>
```

Stable since 1.63.0.

This impl allows implementing traits that require `AsRawFd` on Arc.

```rust
# #[cfg(any(unix, target_os = "wasi"))] mod group_cfg {
# #[cfg(target_os = "wasi")]
# use std::os::wasi::io::AsRawFd;
# #[cfg(unix)]
# use std::os::unix::io::AsRawFd;
use std::net::UdpSocket;
use std::sync::Arc;
trait MyTrait: AsRawFd {
}
impl MyTrait for Arc<UdpSocket> {}
impl MyTrait for Box<UdpSocket> {}
# }
```

## `RawFd` type alias

```rust
pub type RawFd = c_int;
```

`std::os::fd::RawFd`, also `std::os::unix::io::RawFd`, `std::os::wasi::io::RawFd`. Stable since 1.0.0.

Raw file descriptors.

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/raw.rs#L43).
