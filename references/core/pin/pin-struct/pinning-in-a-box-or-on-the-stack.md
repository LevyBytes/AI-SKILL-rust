# `Pin`: pinning in a `Box` or on the stack with `pin!`

## Pinning a value inside a [`Box`](../../../alloc/boxed/box-struct/box-struct.md)

The simplest and most flexible way to pin a value that does not implement [`Unpin`](../../marker/unpin-trait.md) is to put
that value inside a [`Box`](../../../alloc/boxed/box-struct/box-struct.md) and then turn that [`Box`](../../../alloc/boxed/box-struct/box-struct.md) into a "pinning [`Box`](../../../alloc/boxed/box-struct/box-struct.md)" by wrapping it
in a [`Pin`](pin-struct.md). You can do both of these in a single step using [`Box::pin`](../../../alloc/boxed/box-struct/construction/pin-pin-in-and-into-pin.md#pin). Let's see an
example of using this flow to pin a [`Future`](../../future/future-trait.md) returned from calling an `async fn`, a common
use case as described above.

```rust
use std::pin::Pin;

async fn add_one(x: u32) -> u32 {
    x + 1
}

// Call the async function to get a future back
let fut = add_one(42);

// Pin the future inside a pinning box
let pinned_fut: Pin<Box<_>> = Box::pin(fut);
```

If you have a value which is already boxed, for example a [`Box<dyn Future>`](../../../alloc/boxed/box-struct/box-struct.md), you can pin
that value in-place at its current memory address using [`Box::into_pin`](../../../alloc/boxed/box-struct/construction/pin-pin-in-and-into-pin.md#into_pin).

```rust
use std::pin::Pin;
use std::future::Future;

async fn add_one(x: u32) -> u32 {
    x + 1
}

fn boxed_add_one(x: u32) -> Box<dyn Future<Output = u32>> {
    Box::new(add_one(x))
}

let boxed_fut = boxed_add_one(42);

// Pin the future inside the existing box
let pinned_fut: Pin<Box<_>> = Box::into_pin(boxed_fut);
```

There are similar pinning methods offered on the other standard library smart pointer types
as well, like [`Rc`](../../../alloc/rc/rc-struct/rc-struct.md) and [`Arc`](../../../alloc/sync/arc-struct/arc-struct.md).

## Pinning a value on the stack using [`pin!`](../pin-macro.md)

There are some situations where it is desirable or even required (for example, in a `#[no_std]`
context where you don't have access to the standard library or allocation in general) to
pin a value which does not implement [`Unpin`](../../marker/unpin-trait.md) to its location on the stack. Doing so is
possible using the [`pin!`](../pin-macro.md) macro. See its documentation for more.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1091).
