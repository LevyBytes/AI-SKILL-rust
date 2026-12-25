# `std::task::Waker` struct

`std::task::Waker`, also `core::task::Waker`.

```rust
#[repr(transparent)]
pub struct Waker { /* private fields */ }
```

Stable since 1.36.0.

A `Waker` is a handle for waking up a task by notifying its executor that it
is ready to be run.

This handle encapsulates a [`RawWaker`](../raw-waker-struct.md) instance, which defines the
executor-specific wakeup behavior.

The typical life of a `Waker` is that it is constructed by an executor, wrapped in a
[`Context`](../context-struct.md), then passed to [`Future::poll()`](../../future/future-poll.md). Then, if the future chooses to return
[`Poll::Pending`](../poll-enum/poll-enum.md), it must also store the waker somehow and call [`Waker::wake()`](wake-and-wake-by-ref.md#wake) when
the future should be polled again.

Implements [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md), [`Send`](../../marker/send-trait.md), and [`Sync`](../../marker/sync-trait.md); therefore, a waker may be invoked
from any thread, including ones not in any way managed by the executor. For example,
this might be done to wake a future when a blocking function call completes on another
thread.

Note that it is preferable to use `waker.clone_from(&new_waker)` instead
of `*waker = new_waker.clone()`, as the former will avoid cloning the waker
unnecessarily if the two wakers [wake the same task](will-wake.md).

Constructing a `Waker` from a [`RawWaker`](../raw-waker-struct.md) is unsafe.
Implementing the [`Wake`](../../../alloc/task/wake-trait.md) trait is a safe alternative that requires memory allocation.

## Trait implementations

```rust
impl Unpin for Waker
impl Send for Waker
impl Sync for Waker
impl Clone for Waker
impl Drop for Waker
impl Debug for Waker
impl AsRef<LocalWaker> for Waker
```

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L407).
