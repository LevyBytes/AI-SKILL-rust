# `std::task::LocalWake` trait

```rust
pub trait LocalWake
```

`std::task::LocalWake`, also `alloc::task::LocalWake`. Nightly-only: `local_waker`.

An analogous trait to `Wake` but used to construct a `LocalWaker`.

This API works in exactly the same way as `Wake`,
except that it uses an `Rc` instead of an `Arc`,
and the result is a `LocalWaker` instead of a `Waker`.

The benefits of using `LocalWaker` over `Waker` are that it allows the local waker
to hold data that does not implement `Send` and `Sync`. Additionally, it saves calls
to `Arc::clone`, which requires atomic synchronization.

## Examples

This is a simplified example of a `spawn` and a `block_on` function. The `spawn` function
is used to push new tasks onto the run queue, while the block on function will remove them
and poll them. When a task is woken, it will put itself back on the run queue to be polled
by the executor.

**Note:** This example trades correctness for simplicity. A real world example would interleave
poll calls with calls to an io reactor to wait for events instead of spinning on a loop.

The full example is in [local-wake-trait-example.rs](../../../assets/alloc/local-wake-trait-example.rs), 65 lines.

## `wake`

```rust
fn wake(self: Rc<Self>)
```

Required. Nightly-only: `local_waker`.

Wake this task.

## `wake_by_ref`

```rust
fn wake_by_ref(self: &Rc<Self>)
```

Provided. Nightly-only: `local_waker`.

Wake this task without consuming the local waker.

If an executor supports a cheaper way to wake without consuming the
waker, it should override this method. By default, it clones the
[`Rc`](../rc/rc-struct/rc-struct.md) and calls [`wake`](../../core/task/local-waker-struct/wake-and-wake-by-ref.md) on the clone.

Source: [`task.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/task.rs#L316).
