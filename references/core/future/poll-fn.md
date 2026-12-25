# `std::future`: `poll_fn` and `PollFn`

## `PollFn` struct

```rust
#[must_use = "futures do nothing unless you `.await` or poll them"]
pub struct PollFn<F> { /* private fields */ }
```

`std::future::PollFn`, also `core::future::PollFn`. Stable since 1.64.0.

A Future that wraps a function returning [`Poll`](../task/poll-enum/poll-enum.md).

This `struct` is created by `poll_fn()`. See its
documentation for more.

### Trait implementations

```rust
impl<F: Unpin> Unpin for PollFn<F>
impl<F> Debug for PollFn<F>
impl<T, F> Future for PollFn<F> where F: FnMut(&mut Context<'_>) -> Poll<T>
```

## `std::future::poll_fn` function

```rust
pub fn poll_fn<T, F>(f: F) -> PollFn<F>
where
    F: FnMut(&mut Context<'_>) -> Poll<T>,
```

`std::future::poll_fn`, also `core::future::poll_fn`. Stable since 1.64.0.

Creates a future that wraps a function returning [`Poll`](../task/poll-enum/poll-enum.md).

Polling the future delegates to the wrapped function. If the returned future is pinned, then the
captured environment of the wrapped function is also pinned in-place, so as long as the closure
does not move out of its captures it can soundly create pinned references to them.

## Examples

```rust
# async fn run() {
use core::future::poll_fn;
use std::task::{Context, Poll};

fn read_line(_cx: &mut Context<'_>) -> Poll<String> {
    Poll::Ready("Hello, World!".into())
}

let read_future = poll_fn(read_line);
assert_eq!(read_future.await, "Hello, World!".to_owned());
# }
```

Source: [`poll_fn.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/poll_fn.rs#L128).
