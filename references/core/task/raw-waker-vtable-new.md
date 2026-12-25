# `RawWakerVTable`: `new`

```rust
pub const fn new(
    clone: unsafe fn(*const ()) -> RawWaker,
    wake: unsafe fn(*const ()),
    wake_by_ref: unsafe fn(*const ()),
    drop: unsafe fn(*const ()),
) -> Self
```

`impl RawWakerVTable`. Stable since 1.36.0; const since 1.36.0.

Creates a new `RawWakerVTable` from the provided `clone`, `wake`,
`wake_by_ref`, and `drop` functions.

If the [`RawWaker`](raw-waker-struct.md) will be used to construct a [`Waker`](waker-struct/waker-struct.md) then
these functions must all be thread-safe (even though [`RawWaker`](raw-waker-struct.md) is
[`!Send + !Sync`](../marker/send-trait.md)). This is because [`Waker`](waker-struct/waker-struct.md) is [`Send + Sync`](../marker/send-trait.md),
and it may be moved to arbitrary threads or invoked by `&` reference. For example,
this means that if the `clone` and `drop` functions manage a reference count,
they must do so atomically.

However, if the [`RawWaker`](raw-waker-struct.md) will be used to construct a [`LocalWaker`](local-waker-struct/local-waker-struct.md) instead, then
these functions don't need to be thread safe. This means that [`!Send + !Sync`](../marker/send-trait.md)
data can be stored in the data pointer, and reference counting does not need any atomic
synchronization. This is because [`LocalWaker`](local-waker-struct/local-waker-struct.md) is not thread safe itself, so it cannot
be sent across threads.

## `clone`

This function will be called when the [`RawWaker`](raw-waker-struct.md) gets cloned, e.g. when
the [`Waker`](waker-struct/waker-struct.md)/[`LocalWaker`](local-waker-struct/local-waker-struct.md) in which the [`RawWaker`](raw-waker-struct.md) is stored gets cloned.

The implementation of this function must retain all resources that are
required for this additional instance of a [`RawWaker`](raw-waker-struct.md) and associated
task. Calling `wake` on the resulting [`RawWaker`](raw-waker-struct.md) should result in a wakeup
of the same task that would have been awoken by the original [`RawWaker`](raw-waker-struct.md).

## `wake`

This function will be called when `wake` is called on the [`Waker`](waker-struct/waker-struct.md).
It must wake up the task associated with this [`RawWaker`](raw-waker-struct.md).

The implementation of this function must make sure to release any
resources that are associated with this instance of a [`RawWaker`](raw-waker-struct.md) and
associated task.

## `wake_by_ref`

This function will be called when `wake_by_ref` is called on the [`Waker`](waker-struct/waker-struct.md).
It must wake up the task associated with this [`RawWaker`](raw-waker-struct.md).

This function is similar to `wake`, but must not consume the provided data
pointer.

## `drop`

This function will be called when a [`Waker`](waker-struct/waker-struct.md)/[`LocalWaker`](local-waker-struct/local-waker-struct.md) gets
dropped.

The implementation of this function must make sure to release any
resources that are associated with this instance of a [`RawWaker`](raw-waker-struct.md) and
associated task.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L196).
