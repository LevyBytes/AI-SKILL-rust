# `Pin`: pinning values, and the simple case of `Unpin` types

## Pinning values with [`Pin<Ptr>`](pin-struct.md)

In order to pin a value, we wrap a *pointer to that value* (of some type `Ptr`) in a
[`Pin<Ptr>`](pin-struct.md). [`Pin<Ptr>`](pin-struct.md) can wrap any pointer type, forming a promise that the **pointee**
will not be *moved* or [otherwise invalidated](../the-drop-guarantee.md#subtle-details-and-the-drop-guarantee). If the pointee value's type
implements [`Unpin`](../../marker/unpin-trait.md), we are free to disregard these requirements entirely and can wrap any
pointer to that value in [`Pin`](pin-struct.md) directly via [`Pin::new`](new-and-into-inner.md#new). If the pointee value's type does
not implement [`Unpin`](../../marker/unpin-trait.md), then Rust will not let us use the [`Pin::new`](new-and-into-inner.md#new) function directly and
we'll need to construct a [`Pin`](pin-struct.md)-wrapped pointer in one of the more specialized manners
discussed below.

We call such a [`Pin`](pin-struct.md)-wrapped pointer a **pinning pointer** (or pinning ref, or pinning
[`Box`](../../../alloc/boxed/box-struct/box-struct.md), etc.) because its existence is the thing that is pinning the underlying pointee in
place: it is the metaphorical "pin" securing the data in place on the pinboard (in memory).

It is important to stress that the thing in the [`Pin`](pin-struct.md) is not the value which we want to pin
itself, but rather a pointer to that value! A [`Pin<Ptr>`](pin-struct.md) does not pin the `Ptr` but rather
the pointer's ***pointee** value*.

The most common set of types which require pinning related guarantees for soundness are the
compiler-generated state machines that implement [`Future`](../../future/future-trait.md) for the return value of
`async fn`s. These compiler-generated [`Future`](../../future/future-trait.md)s may contain self-referential pointers, one
of the most common use cases for [`Pin`](pin-struct.md). More details on this point are provided in the
[`pin` module](../pin-module.md) docs, but suffice it to say they require the guarantees provided by pinning to
be implemented soundly.

This requirement for the implementation of `async fn`s means that the [`Future`](../../future/future-trait.md) trait
requires all calls to [`poll`](../../future/future-poll.md) to use a [`self: Pin<&mut Self>`](pin-struct.md) parameter instead
of the usual `&mut self`. Therefore, when manually polling a future, you will need to pin it
first.

You may notice that `async fn`-sourced [`Future`](../../future/future-trait.md)s are only a small percentage of all
[`Future`](../../future/future-trait.md)s that exist, yet we had to modify the signature of [`poll`](../../future/future-poll.md) for all [`Future`](../../future/future-trait.md)s
to accommodate them. This is unfortunate, but there is a way that the language attempts to
alleviate the extra friction that this API choice incurs: the [`Unpin`](../../marker/unpin-trait.md) trait.

The vast majority of Rust types have no reason to ever care about being pinned. These
types implement the [`Unpin`](../../marker/unpin-trait.md) trait, which entirely opts all values of that type out of
pinning-related guarantees. For values of these types, pinning a value by pointing to it with a
[`Pin<Ptr>`](pin-struct.md) will have no actual effect.

The reason this distinction exists is exactly to allow APIs like [`Future::poll`](../../future/future-poll.md) to take a
[`Pin<Ptr>`](pin-struct.md) as an argument for all types while only forcing [`Future`](../../future/future-trait.md) types that actually
care about pinning guarantees pay the ergonomics cost. For the majority of [`Future`](../../future/future-trait.md) types
that don't have a reason to care about being pinned and therefore implement [`Unpin`](../../marker/unpin-trait.md), the
[`Pin<&mut Self>`](pin-struct.md) will act exactly like a regular `&mut Self`, allowing direct
access to the underlying value. Only types that *don't* implement [`Unpin`](../../marker/unpin-trait.md) will be restricted.

## Pinning a value of a type that implements [`Unpin`](../../marker/unpin-trait.md)

If the type of the value you need to "pin" implements [`Unpin`](../../marker/unpin-trait.md), you can trivially wrap any
pointer to that value in a [`Pin`](pin-struct.md) by calling [`Pin::new`](new-and-into-inner.md#new).

```rust
use std::pin::Pin;

// Create a value of a type that implements `Unpin`
let mut unpin_future = std::future::ready(5);

// Pin it by creating a pinning mutable reference to it (ready to be `poll`ed!)
let my_pinned_unpin_future: Pin<&mut _> = Pin::new(&mut unpin_future);
```

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1091).
