# `std::task::ready` macro

```rust
pub macro ready($e:expr) {
    ...
}
```

`std::task::ready`, also `core::task::ready`. Stable since 1.64.0.

Extracts the successful type of a [`Poll<T>`](poll-enum/poll-enum.md).

This macro bakes in propagation of [`Pending`](poll-enum/poll-enum.md) signals by returning early.

## Examples

```rust
use std::task::{ready, Context, Poll};
use std::future::{self, Future};
use std::pin::Pin;

pub fn do_poll(cx: &mut Context<'_>) -> Poll<()> {
    let mut fut = future::ready(42);
    let fut = Pin::new(&mut fut);

    let num = ready!(fut.poll(cx));
    # let _ = num;
    // ... use num

    Poll::Ready(())
}
```

The `ready!` call expands to:

```rust
# use std::task::{Context, Poll};
# use std::future::{self, Future};
# use std::pin::Pin;
#
# pub fn do_poll(cx: &mut Context<'_>) -> Poll<()> {
    # let mut fut = future::ready(42);
    # let fut = Pin::new(&mut fut);
    #
let num = match fut.poll(cx) {
    Poll::Ready(t) => t,
    Poll::Pending => return Poll::Pending,
};
    # let _ = num; // to silence unused warning
    # // ... use num
    #
    # Poll::Ready(())
# }
```

Source: [`ready.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/ready.rs#L50).
