# `std::os::linux::process::CommandExt`: `create_pidfd`

```rust
pub trait CommandExt
```

`std::os::linux::process::CommandExt`. Nightly-only: `linux_pidfd`.

Os-specific extensions for [`Command`](../../../process/command-struct/command-struct.md)

## `create_pidfd`

```rust
fn create_pidfd(&mut self, val: bool) -> &mut Command
```

Required. Nightly-only: `linux_pidfd`.

Sets whether a [`PidFd`](pid-fd-struct.md) should be created for the [`Child`](../../../process/child-struct/child-struct.md)
spawned by this [`Command`](../../../process/command-struct/command-struct.md).
By default, no pidfd will be created.

The pidfd can be retrieved from the child with [`pidfd`](child-ext-trait.md#pidfd) or [`into_pidfd`](child-ext-trait.md#into_pidfd).

A pidfd will only be created if it is possible to do so
in a guaranteed race-free manner. Otherwise, [`pidfd`](child-ext-trait.md#pidfd) will return an error.

If a pidfd has been successfully created and not been taken from the `Child`
then calls to `kill()`, `wait()` and `try_wait()` will use the pidfd
instead of the pid. This can prevent pid recycling races, e.g.
those  caused by rogue libraries in the same process prematurely reaping
zombie children via `waitpid(-1, ...)` calls.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/linux/process.rs#L190).
