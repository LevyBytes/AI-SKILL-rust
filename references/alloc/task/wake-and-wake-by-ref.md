# `Wake`: the methods `wake` and `wake_by_ref`

## `wake`

```rust
fn wake(self: Arc<Self>)
```

Required. Stable since 1.51.0.

Wake this task.

## `wake_by_ref`

```rust
fn wake_by_ref(self: &Arc<Self>)
```

Provided. Stable since 1.51.0.

Wake this task without consuming the waker.

If an executor supports a cheaper way to wake without consuming the
waker, it should override this method. By default, it clones the
[`Arc`](../sync/arc-struct/arc-struct.md) and calls [`wake`](#wake) on the clone.

Source: [`task.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/task.rs#L98).
