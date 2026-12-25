# `std::os::linux::process::ChildExt`: `pidfd` and `into_pidfd`

```rust
pub trait ChildExt
```

`std::os::linux::process::ChildExt`. Nightly-only: `linux_pidfd`.

Os-specific extensions for [`Child`](../../../process/child-struct/child-struct.md)

## `pidfd`

```rust
fn pidfd(&self) -> Result<&PidFd>
```

Required. Nightly-only: `linux_pidfd`.

Obtains a reference to the [`PidFd`](pid-fd-struct.md) created for this [`Child`](../../../process/child-struct/child-struct.md), if available.

A pidfd will only be available if its creation was requested with
[`create_pidfd`](command-ext-trait.md#create_pidfd) when the corresponding [`Command`](../../../process/command-struct/command-struct.md) was created.

Even if requested, a pidfd may not be available due to an older
version of Linux being in use, or if some other error occurred.

## `into_pidfd`

```rust
fn into_pidfd(self) -> Result<PidFd, Self>
where
    Self: Sized,
```

Required. Nightly-only: `linux_pidfd`.

Returns the [`PidFd`](#pidfd) created for this [`Child`](../../../process/child-struct/child-struct.md), if available.
Otherwise self is returned.

A pidfd will only be available if its creation was requested with
[`create_pidfd`](command-ext-trait.md#create_pidfd) when the corresponding [`Command`](../../../process/command-struct/command-struct.md) was created.

Taking ownership of the PidFd consumes the Child to avoid pid reuse
races. Use [`pidfd`](#pidfd) and [`BorrowedFd::try_clone_to_owned`](../../fd/borrowed-fd-struct.md#try_clone_to_owned) if
you don't want to disassemble the Child yet.

Even if requested, a pidfd may not be available due to an older
version of Linux being in use, or if some other error occurred.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/process.rs#L151).
