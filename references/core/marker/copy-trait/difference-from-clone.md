# `Copy`: difference from `Clone`

## What's the difference between `Copy` and `Clone`?

Copies happen implicitly, for example as part of an assignment `y = x`. The behavior of
`Copy` is not overloadable; it is always a simple bit-wise copy.

Cloning is an explicit action, `x.clone()`. The implementation of [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md) can
provide any type-specific behavior necessary to duplicate values safely. For example,
the implementation of [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md) for [`String`](../../../alloc/string/string-struct/string-struct.md) needs to copy the pointed-to string
buffer in the heap. A simple bitwise copy of [`String`](../../../alloc/string/string-struct/string-struct.md) values would merely copy the
pointer, leading to a double free down the line. For this reason, [`String`](../../../alloc/string/string-struct/string-struct.md) is [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md)
but not `Copy`.

[`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md) is a supertrait of `Copy`, so everything which is `Copy` must also implement
[`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md). If a type is `Copy` then its [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md) implementation only needs to return `*self`
(see the example above).

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L454).
