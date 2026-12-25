# `std::task::ContextBuilder` struct

`std::task::ContextBuilder`, also `core::task::ContextBuilder`.

```rust
pub struct ContextBuilder<'a> { /* private fields */ }
```

Nightly-only: `local_waker`.

A Builder used to construct a `Context` instance
with support for `LocalWaker`.

## Examples

```rust
#![feature(local_waker)]
use std::task::{ContextBuilder, LocalWaker, Waker, Poll};
use std::future::Future;

let local_waker = LocalWaker::noop();
let waker = Waker::noop();

let mut cx = ContextBuilder::from_waker(&waker)
    .local_waker(&local_waker)
    .build();

let mut future = std::pin::pin!(async { 20 });
let poll = future.as_mut().poll(&mut cx);
assert_eq!(poll, Poll::Ready(20));

```

## Trait implementations

```rust
impl<'a> Debug for ContextBuilder<'a>
```

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L301).
