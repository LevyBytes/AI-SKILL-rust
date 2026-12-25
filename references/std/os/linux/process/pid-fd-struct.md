# `std::os::linux::process::PidFd` struct

```rust
#[repr(transparent)]
pub struct PidFd { /* private fields */ }
```

`std::os::linux::process::PidFd`. Nightly-only: `linux_pidfd`.

This type represents a file descriptor that refers to a process.

A `PidFd` can be obtained by setting the corresponding option on [`Command`](../../../process/command-struct/command-struct.md)
with [`create_pidfd`](command-ext-trait.md#create_pidfd). Subsequently, the created pidfd can be retrieved
from the [`Child`](../../../process/child-struct/child-struct.md) by calling [`pidfd`](child-ext-trait.md#pidfd) or [`into_pidfd`](child-ext-trait.md#into_pidfd).

## Examples

```rust,ignore
#![feature(linux_pidfd)]
use std::os::linux::process::{CommandExt, ChildExt};
use std::process::Command;

let mut child = Command::new("echo")
    .create_pidfd(true)
    .spawn()
    .expect("Failed to spawn child");

let pidfd = child
    .into_pidfd()
    .expect("Failed to retrieve pidfd");

// The file descriptor will be closed when `pidfd` is dropped.
```

Refer to the man page of [`pidfd_open(2)`](https://man7.org/linux/man-pages/man2/pidfd_open.2.html) for further details.

## `kill`

```rust
pub fn kill(&self) -> Result<()>
```

`impl PidFd`. Nightly-only: `linux_pidfd`.

Forces the child process to exit.

Unlike [`Child::kill`](../../../process/child-struct/kill.md) it is possible to attempt to kill
reaped children since PidFd does not suffer from pid recycling
races. But doing so will return an Error.

## `wait`

```rust
pub fn wait(&self) -> Result<ExitStatus>
```

`impl PidFd`. Nightly-only: `linux_pidfd`.

Waits for the child to exit completely, returning the status that it exited with.

Unlike [`Child::wait`](../../../process/child-struct/wait-and-try-wait.md#wait) it does not ensure that the stdin handle is closed.

Additionally on kernels prior to 6.15 only the first attempt to
reap a child will return an ExitStatus, further attempts
will return an Error.

## `try_wait`

```rust
pub fn try_wait(&self) -> Result<Option<ExitStatus>>
```

`impl PidFd`. Nightly-only: `linux_pidfd`.

Attempts to collect the exit status of the child if it has already exited.

On kernels prior to 6.15, and unlike [`Child::try_wait`](../../../process/child-struct/wait-and-try-wait.md#try_wait), only the first attempt
to reap a child will return an ExitStatus, further attempts will return an Error.

## Trait implementations

```rust
impl Debug for PidFd
impl AsRawFd for PidFd
impl FromRawFd for PidFd
impl IntoRawFd for PidFd
impl AsFd for PidFd
impl From<OwnedFd> for PidFd
impl From<PidFd> for OwnedFd
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/process.rs#L52).
