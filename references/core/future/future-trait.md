# `std::future::Future` trait, its `Output` type and the `std::future` module

## `std::future::Future` trait

```rust
#[must_use = "futures do nothing unless you `.await` or poll them"]
pub trait Future
```

`std::future::Future`, also `core::future::Future`.

Stable since 1.36.0.

A future represents an asynchronous computation, commonly obtained by use of
[`async`](../../std/keywords/async-and-await.md).

A future is a value that might not have finished computing yet. This kind of
"asynchronous value" makes it possible for a thread to continue doing useful
work while it waits for the value to become available.

### The `poll` method

The core method of future, `poll`, *attempts* to resolve the future into a
final value. This method does not block if the value is not ready. Instead,
the current task is scheduled to be woken up when it's possible to make
further progress by `poll`ing again. The `context` passed to the `poll`
method can provide a [`Waker`](../task/waker-struct/waker-struct.md), which is a handle for waking up the current
task.

When using a future, you generally won't call `poll` directly, but instead
`.await` the value.

## `Output`

```rust
type Output
```

Required. Stable since 1.36.0.

The type of value produced on completion.

## `std::future` module

Module `std::future`, also `core::future`. Stable since 1.36.0.

Asynchronous basic functionality.

Please see the fundamental [`async`](../../std/keywords/async-and-await.md) and [`await`](../../std/keywords/async-and-await.md) keywords and the [async book](https://rust-lang.github.io/async-book/)
for more information on asynchronous programming in Rust.

Source: [`future.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/future.rs#L37), [`future`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/mod.rs).
