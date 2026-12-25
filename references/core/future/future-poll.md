# `Future`: `poll`

```rust
fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>
```

Required. Stable since 1.36.0.

Attempts to resolve the future to a final value, registering
the current task for wakeup if the value is not yet available.

## Return value

This function returns:

- [`Poll::Pending`](../task/poll-enum/poll-enum.md) if the future is not ready yet
- [`Poll::Ready(val)`](../task/poll-enum/poll-enum.md) with the result `val` of this future if it
  finished successfully.

Once a future has finished, clients should not `poll` it again.

When a future is not ready yet, `poll` returns `Poll::Pending` and
stores a clone of the [`Waker`](../task/waker-struct/waker-struct.md) copied from the current [`Context`](../task/context-struct.md).
This [`Waker`](../task/waker-struct/waker-struct.md) is then woken once the future can make progress.
For example, a future waiting for a socket to become
readable would call `.clone()` on the [`Waker`](../task/waker-struct/waker-struct.md) and store it.
When a signal arrives elsewhere indicating that the socket is readable,
[`Waker::wake`](../task/waker-struct/wake-and-wake-by-ref.md#wake) is called and the socket future's task is awoken.
Once a task has been woken up, it should attempt to `poll` the future
again, which may or may not produce a final value.

Note that on multiple calls to `poll`, only the [`Waker`](../task/waker-struct/waker-struct.md) from the
[`Context`](../task/context-struct.md) passed to the most recent call should be scheduled to
receive a wakeup.

## Runtime characteristics

Futures alone are *inert*; they must be *actively* `poll`ed for the
underlying computation to make progress, meaning that each time the
current task is woken up, it should actively re-`poll` pending futures
that it still has an interest in.

Having said that, some Futures may represent a value that is being
computed in a different task. In this case, the future's underlying
computation is simply acting as a conduit for a value being computed
by that other task, which will proceed independently of the Future.
Futures of this kind are typically obtained when spawning a new task into an
async runtime.

The `poll` function should not be called repeatedly in a tight loop --
instead, it should only be called when the future indicates that it is
ready to make progress (by calling `wake()`). If you're familiar with the
`poll(2)` or `select(2)` syscalls on Unix it's worth noting that futures
typically do *not* suffer the same problems of "all wakeups must poll
all events"; they are more like `epoll(4)`.

An implementation of `poll` should strive to return quickly, and should
not block. Returning quickly prevents unnecessarily clogging up
threads or event loops. If it is known ahead of time that a call to
`poll` may end up taking a while, the work should be offloaded to a
thread pool (or something similar) to ensure that `poll` can return
quickly.

## Panics

Once a future has completed (returned `Ready` from `poll`), calling its
`poll` method again may panic, block forever, or cause other kinds of
problems; the `Future` trait places no requirements on the effects of
such a call. However, as the `poll` method is not marked `unsafe`,
Rust's usual rules apply: calls must never cause undefined behavior
(memory corruption, incorrect use of `unsafe` functions, or the like),
regardless of the future's state.

Source: [`future.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/future.rs#L113).
