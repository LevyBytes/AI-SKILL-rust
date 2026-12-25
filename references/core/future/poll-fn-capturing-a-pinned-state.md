# `std::future::poll_fn`: capturing pinned futures in the closure

## Capturing a pinned state

Example of a closure wrapping inner futures:

```rust
# async fn run() {
use core::future::{self, Future};
use core::task::Poll;

/// Resolves to the first future that completes. In the event of a tie, `a` wins.
fn naive_select<T>(
    a: impl Future<Output = T>,
    b: impl Future<Output = T>,
) -> impl Future<Output = T>
{
    let (mut a, mut b) = (Box::pin(a), Box::pin(b));
    future::poll_fn(move |cx| {
        if let Poll::Ready(r) = a.as_mut().poll(cx) {
            Poll::Ready(r)
        } else if let Poll::Ready(r) = b.as_mut().poll(cx) {
            Poll::Ready(r)
        } else {
            Poll::Pending
        }
    })
}

let a = async { 42 };
let b = future::pending();
let v = naive_select(a, b).await;
assert_eq!(v, 42);

let a = future::pending();
let b = async { 27 };
let v = naive_select(a, b).await;
assert_eq!(v, 27);

let a = async { 42 };
let b = async { 27 };
let v = naive_select(a, b).await;
assert_eq!(v, 42); // biased towards `a` in case of tie!
# }
```

This time without [`Box::pin`](../../alloc/boxed/box-struct/construction/pin-pin-in-and-into-pin.md#pin)ning:

```rust
# async fn run() {
use core::future::{self, Future};
use core::pin::pin;
use core::task::Poll;

/// Resolves to the first future that completes. In the event of a tie, `a` wins.
fn naive_select<T>(
    a: impl Future<Output = T>,
    b: impl Future<Output = T>,
) -> impl Future<Output = T>
{
    async {
        let (mut a, mut b) = (pin!(a), pin!(b));
        future::poll_fn(move |cx| {
            if let Poll::Ready(r) = a.as_mut().poll(cx) {
                Poll::Ready(r)
            } else if let Poll::Ready(r) = b.as_mut().poll(cx) {
                Poll::Ready(r)
            } else {
                Poll::Pending
            }
        }).await
    }
}

let a = async { 42 };
let b = future::pending();
let v = naive_select(a, b).await;
assert_eq!(v, 42);
# }
```

  - Notice how, by virtue of being in an `async` context, we have been able to make the [`pin!`](../pin/pin-macro.md)
    macro work, thereby avoiding any need for the `unsafe`
    [`Pin::new_unchecked(&mut fut)`](../pin/pin-struct/new-unchecked.md) constructor.

Source: [`poll_fn.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/poll_fn.rs#L115).
