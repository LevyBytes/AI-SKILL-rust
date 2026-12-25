# `Waker`: `noop`

```rust
#[must_use]
pub const fn noop() -> &'static Waker
```

`impl Waker`. Stable since 1.85.0; const since 1.85.0.

Returns a reference to a `Waker` that does nothing when used.

This is mostly useful for writing tests that need a [`Context`](../context-struct.md) to poll
some futures, but are not expecting those futures to wake the waker or
do not need to do anything specific if it happens.

More generally, using `Waker::noop()` to poll a future
means discarding the notification of when the future should be polled again.
So it should only be used when such a notification will not be needed to make progress.

If an owned `Waker` is needed, `clone()` this one.

## Examples

```rust
use std::future::Future;
use std::task;

let mut cx = task::Context::from_waker(task::Waker::noop());

let mut future = Box::pin(async { 10 });
assert_eq!(future.as_mut().poll(&mut cx), task::Poll::Ready(10));
```

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L568).
