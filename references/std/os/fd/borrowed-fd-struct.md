# `std::os::fd::BorrowedFd` struct

```rust
#[repr(transparent)]
pub struct BorrowedFd<'fd> { /* private fields */ }
```

`std::os::fd::BorrowedFd`, also `std::os::unix::io::BorrowedFd`, `std::os::wasi::io::BorrowedFd`. Stable since 1.63.0.

A borrowed file descriptor.

This has a lifetime parameter to tie it to the lifetime of something that owns the file
descriptor. For the duration of that lifetime, it is guaranteed that nobody will close the file
descriptor.

This uses `repr(transparent)` and has the representation of a host file
descriptor, so it can be used in FFI in places where a file descriptor is
passed as an argument, it is not captured or consumed, and it never has the
value `-1`.

This type does not have a [`ToOwned`](../../../alloc/borrow-module-and-to-owned.md)
implementation. Calling `.to_owned()` on a variable of this type will call
it on `&BorrowedFd` and use `Clone::clone()` like `ToOwned` does for all
types implementing `Clone`. The result will be descriptor borrowed under
the same lifetime.

To obtain an [`OwnedFd`](owned-fd-struct/owned-fd-struct.md), you can use [`BorrowedFd::try_clone_to_owned`](#try_clone_to_owned)
instead, but this is not supported on all platforms.

## `borrow_raw`

```rust
pub const unsafe fn borrow_raw(fd: RawFd) -> Self
```

`impl BorrowedFd<'_>`. Stable since 1.63.0; const since 1.63.0.

Returns a `BorrowedFd` holding the given raw file descriptor.

### Safety

The resource pointed to by `fd` must remain open for the duration of
the returned `BorrowedFd`.

### Panics

Panics if the raw file descriptor has the value `-1`.

## `try_clone_to_owned`

```rust
pub fn try_clone_to_owned(&self) -> Result<OwnedFd>
```

`impl BorrowedFd<'_>`. Stable since 1.63.0.

Creates a new `OwnedFd` instance that shares the same underlying file
description as the existing `BorrowedFd` instance.

## Trait implementations

```rust
impl<'fd> Copy for BorrowedFd<'fd>
impl<'fd> Clone for BorrowedFd<'fd>
impl AsRawFd for BorrowedFd<'_>
impl Debug for BorrowedFd<'_>
impl IsTerminal for BorrowedFd<'_>
impl AsFd for BorrowedFd<'_>
```

Source: [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs#L52).
