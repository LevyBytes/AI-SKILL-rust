# `std::os::fd::FromRawFd` trait

```rust
pub trait FromRawFd
```

`std::os::fd::FromRawFd`, also `std::os::unix::io::FromRawFd`, `std::os::wasi::io::FromRawFd`. Stable since 1.1.0.

A trait to express the ability to construct an object from a raw file
descriptor.

## `from_raw_fd`

```rust
unsafe fn from_raw_fd(fd: RawFd) -> Self
```

Required. Stable since 1.1.0.

Constructs a new instance of `Self` from the given raw file
descriptor.

This function is typically used to **consume ownership** of the
specified file descriptor. When used in this way, the returned object
will take responsibility for closing it when the object goes out of
scope.

However, consuming ownership is not strictly required. Use a
[`From<OwnedFd>::from`](../../../core/convert/from-trait/from-trait-and-method.md) implementation for an API which strictly
consumes ownership.

### Safety

The `fd` passed in must be an [owned file descriptor](../../io/io-safety.md#io-safety);
in particular, it must be open.

### Example

```rust,no_run
use std::fs::File;
# use std::io;
#[cfg(any(unix, target_os = "wasi"))]
use std::os::fd::{FromRawFd, IntoRawFd, RawFd};

let f = File::open("foo.txt")?;
# #[cfg(any(unix, target_os = "wasi"))]
let raw_fd: RawFd = f.into_raw_fd();
// SAFETY: no other functions should call `from_raw_fd`, so there
// is only one owner for the file descriptor.
# #[cfg(any(unix, target_os = "wasi"))]
let f = unsafe { File::from_raw_fd(raw_fd) };
# Ok::<(), io::Error>(())
```

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/raw.rs#L76).
