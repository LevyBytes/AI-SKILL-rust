# `std::pin`: how `Deref` and `Pin<Ptr>` interact

## Interaction between [`Deref`](../ops/deref-trait/deref-trait-and-example.md#deref) and [`Pin<Ptr>`](pin-struct/pin-struct.md)

Since [`Pin<Ptr>`](pin-struct/pin-struct.md) can wrap any pointer type, it uses [`Deref`](../ops/deref-trait/deref-trait-and-example.md#deref) and [`DerefMut`](../ops/deref-trait/deref-mut-trait.md) in
order to identify the type of the pinned pointee data and provide (restricted) access to it.

A [`Pin<Ptr>`](pin-struct/pin-struct.md) where [`Ptr: Deref`](../ops/deref-trait/deref-trait-and-example.md#deref) is a "`Ptr`-style pinning pointer" to a pinned
[`Ptr::Target`](../ops/deref-trait/deref-trait-and-example.md#target) – so, a [`Pin<Box<T>>`](pin-struct/pin-struct.md) is an owned, pinning pointer to a
pinned `T`, and a [`Pin<Rc<T>>`](pin-struct/pin-struct.md) is a reference-counted, pinning pointer to a
pinned `T`.

[`Pin<Ptr>`](pin-struct/pin-struct.md) also uses the [`<Ptr as Deref>::Target`](../ops/deref-trait/deref-trait-and-example.md#target) type information to modify the
interface it is allowed to provide for interacting with that data (for example, when a
pinning pointer points at pinned data which implements [`Unpin`](../marker/unpin-trait.md), as
[discussed below](unpin.md#unpin)).

[`Pin<Ptr>`](pin-struct/pin-struct.md) requires that implementations of [`Deref`](../ops/deref-trait/deref-trait-and-example.md#deref) and [`DerefMut`](../ops/deref-trait/deref-mut-trait.md) on `Ptr` return a
pointer to the pinned data directly and do not *move* out of the `self` parameter during their
implementation of [`DerefMut::deref_mut`](../ops/deref-trait/deref-mut-method.md). It is unsound for [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code to wrap pointer
types with such "malicious" implementations of [`Deref`](../ops/deref-trait/deref-trait-and-example.md#deref); see [`Pin<Ptr>::new_unchecked`](pin-struct/new-unchecked.md) for
details.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
