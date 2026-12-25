# `std::os::fd::OwnedFd` struct and `try_clone`

## `std::os::fd::OwnedFd` struct

```rust
#[repr(transparent)]
pub struct OwnedFd { /* private fields */ }
```

`std::os::fd::OwnedFd`, also `std::os::unix::io::OwnedFd`, `std::os::wasi::io::OwnedFd`.

Stable since 1.63.0.

An owned file descriptor.

This closes the file descriptor on drop. It is guaranteed that nobody else will close the file
descriptor.

This uses `repr(transparent)` and has the representation of a host file
descriptor, so it can be used in FFI in places where a file descriptor is
passed as a consumed argument or returned as an owned value, and it never
has the value `-1`.

You can use [`AsFd::as_fd`](../as-fd-trait.md#as_fd) to obtain a [`BorrowedFd`](../borrowed-fd-struct.md).

## `try_clone`

```rust
pub fn try_clone(&self) -> Result<Self>
```

`impl OwnedFd`. Stable since 1.63.0.

Creates a new `OwnedFd` instance that shares the same underlying file
description as the existing `OwnedFd` instance.

Source: [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs#L71).
