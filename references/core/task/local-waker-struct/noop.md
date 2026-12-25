# `LocalWaker`: `noop`

```rust
#[must_use]
pub const fn noop() -> &'static LocalWaker
```

`impl LocalWaker`. Nightly-only: `local_waker`.

Returns a reference to a `LocalWaker` that does nothing when used.

This is mostly useful for writing tests that need a [`Context`](../context-struct.md) to poll
some futures, but are not expecting those futures to wake the waker or
do not need to do anything specific if it happens.

More generally, using `LocalWaker::noop()` to poll a future
means discarding the notification of when the future should be polled again,
So it should only be used when such a notification will not be needed to make progress.

If an owned `LocalWaker` is needed, `clone()` this one.

## Examples

```rust
#![feature(local_waker)]
use std::future::Future;
use std::task::{ContextBuilder, LocalWaker, Waker, Poll};

let mut cx = ContextBuilder::from_waker(Waker::noop())
    .local_waker(LocalWaker::noop())
    .build();

let mut future = Box::pin(async { 10 });
assert_eq!(future.as_mut().poll(&mut cx), Poll::Ready(10));
```

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L885).
