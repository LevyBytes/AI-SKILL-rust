# `std::task::LocalWaker` struct

`std::task::LocalWaker`, also `core::task::LocalWaker`.

```rust
#[repr(transparent)]
pub struct LocalWaker { /* private fields */ }
```

Nightly-only: `local_waker`.

A `LocalWaker` is analogous to a [`Waker`](../waker-struct/waker-struct.md), but it does not implement [`Send`](../../marker/send-trait.md) or [`Sync`](../../marker/sync-trait.md).

This handle encapsulates a [`RawWaker`](../raw-waker-struct.md) instance, which defines the
executor-specific wakeup behavior.

Local wakers can be requested from a `Context` with the [`local_waker`](../context-struct.md#local_waker) method.

The typical life of a `LocalWaker` is that it is constructed by an executor, wrapped in a
[`Context`](../context-struct.md) using [`ContextBuilder`](../context-builder-struct/context-builder-struct.md), then passed to [`Future::poll()`](../../future/future-poll.md). Then, if the future chooses to return
[`Poll::Pending`](../poll-enum/poll-enum.md), it must also store the waker somehow and call [`LocalWaker::wake()`](wake-and-wake-by-ref.md#wake) when
the future should be polled again.

Implements [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md), but neither [`Send`](../../marker/send-trait.md) nor [`Sync`](../../marker/sync-trait.md); therefore, a local waker may
not be moved to other threads. In general, when deciding to use wakers or local wakers,
local wakers are preferable unless the waker needs to be sent across threads. This is because
wakers can incur in additional cost related to memory synchronization.

Note that it is preferable to use `local_waker.clone_from(&new_waker)` instead
of `*local_waker = new_waker.clone()`, as the former will avoid cloning the waker
unnecessarily if the two wakers [wake the same task](will-wake.md).

## Examples

Usage of a local waker to implement a future analogous to `std::thread::yield_now()`.

```rust
#![feature(local_waker)]
use std::future::{Future, poll_fn};
use std::task::Poll;

// a future that returns pending once.
fn yield_now() -> impl Future<Output=()> + Unpin {
    let mut yielded = false;
    poll_fn(move |cx| {
        if !yielded {
            yielded = true;
            cx.local_waker().wake_by_ref();
            return Poll::Pending;
        }
        return Poll::Ready(())
    })
}

# async fn __() {
yield_now().await;
# }
```

## Trait implementations

```rust
impl Unpin for LocalWaker
impl Clone for LocalWaker
impl AsRef<LocalWaker> for Waker
impl Drop for LocalWaker
impl Debug for LocalWaker
impl !Send for LocalWaker
impl !Sync for LocalWaker
```

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L741).
