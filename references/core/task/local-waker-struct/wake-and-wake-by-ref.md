# `LocalWaker`: `wake` and `wake_by_ref`

## `wake`

```rust
pub fn wake(self)
```

`impl LocalWaker`. Nightly-only: `local_waker`.

Wakes up the task associated with this `LocalWaker`.

As long as the executor keeps running and the task is not finished, it is
guaranteed that each invocation of [`wake()`](#wake) (or
[`wake_by_ref()`](#wake_by_ref)) will be followed by at least one
[`poll()`](../../future/future-poll.md) of the task to which this `LocalWaker` belongs. This makes
it possible to temporarily yield to other tasks while running potentially
unbounded processing loops.

Note that the above implies that multiple wake-ups may be coalesced into a
single [`poll()`](../../future/future-poll.md) invocation by the runtime.

Also note that yielding to competing tasks is not guaranteed: it is the
executor’s choice which task to run and the executor may choose to run the
current task again.

## `wake_by_ref`

```rust
pub fn wake_by_ref(&self)
```

`impl LocalWaker`. Nightly-only: `local_waker`.

Wakes up the task associated with this `LocalWaker` without consuming the `LocalWaker`.

This is similar to [`wake()`](#wake), but may be slightly less efficient in
the case where an owned `Waker` is available. This method should be preferred to
calling `waker.clone().wake()`.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L768).
