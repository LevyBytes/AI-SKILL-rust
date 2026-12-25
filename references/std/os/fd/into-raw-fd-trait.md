# `std::os::fd::IntoRawFd` trait

```rust
pub trait IntoRawFd
```

`std::os::fd::IntoRawFd`, also `std::os::unix::io::IntoRawFd`, `std::os::wasi::io::IntoRawFd`. Stable since 1.4.0.

A trait to express the ability to consume an object and acquire ownership of
its raw file descriptor.

## `into_raw_fd`

```rust
#[must_use = "losing the raw file descriptor may leak resources"]
fn into_raw_fd(self) -> RawFd
```

Required. Stable since 1.4.0.

Consumes this object, returning the raw underlying file descriptor.

This function is typically used to **transfer ownership** of the underlying
file descriptor to the caller. When used in this way, callers are then the unique
owners of the file descriptor and must close it once it's no longer needed.

However, transferring ownership is not strictly required. Use a
[`Into<OwnedFd>::into`](../../../core/convert/into-trait.md) implementation for an API which strictly
transfers ownership.

### Example

```rust,no_run
use std::fs::File;
# use std::io;
#[cfg(any(unix, target_os = "wasi"))]
use std::os::fd::{IntoRawFd, RawFd};

let f = File::open("foo.txt")?;
#[cfg(any(unix, target_os = "wasi"))]
let raw_fd: RawFd = f.into_raw_fd();
# Ok::<(), io::Error>(())
```

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/raw.rs#L120).
