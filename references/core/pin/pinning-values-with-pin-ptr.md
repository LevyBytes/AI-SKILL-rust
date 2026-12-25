# `std::pin`: pinning a value through `Pin<Ptr>`

## Using [`Pin<Ptr>`](pin-struct/pin-struct.md) to pin values

In order to pin a value, we wrap a *pointer to that value* (of some type `Ptr`) in a
[`Pin<Ptr>`](pin-struct/pin-struct.md). [`Pin<Ptr>`](pin-struct/pin-struct.md) can wrap any pointer type, forming a promise that the **pointee**
will not be *moved* or [otherwise invalidated](the-drop-guarantee.md#subtle-details-and-the-drop-guarantee).

We call such a [`Pin`](pin-struct/pin-struct.md)-wrapped pointer a **pinning pointer,** (or pinning reference, or pinning
`Box`, etc.) because its existence is the thing that is conceptually pinning the underlying
pointee in place: it is the metaphorical "pin" securing the data in place on the pinboard
(in memory).

Notice that the thing wrapped by [`Pin`](pin-struct/pin-struct.md) is not the value which we want to pin itself, but
rather a pointer to that value! A [`Pin<Ptr>`](pin-struct/pin-struct.md) does not pin the `Ptr`; instead, it pins the
pointer's ***pointee** value*.

### Pinning as a library contract

Pinning does not require nor make use of any compiler "magic"[^noalias], only a specific
contract between the [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) parts of a library API and its users.

It is important to stress this point as a user of the [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) parts of the [`Pin`](pin-struct/pin-struct.md) API.
Practically, this means that performing the mechanics of "pinning" a value by creating a
[`Pin<Ptr>`](pin-struct/pin-struct.md) to it *does not* actually change the way the compiler behaves towards the
inner value! It is possible to use incorrect [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code to create a [`Pin<Ptr>`](pin-struct/pin-struct.md) to a
value which does not actually satisfy the invariants that a pinned value must satisfy, and in
this way lead to undefined behavior even in (from that point) fully safe code. Similarly, using
[`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md), one may get access to a bare [`&mut T`](../primitive-types/reference-type/reference-type.md) from a [`Pin<Ptr>`](pin-struct/pin-struct.md) and
use that to invalidly *move* the pinned value out. It is the job of the user of the
[`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) parts of the [`Pin`](pin-struct/pin-struct.md) API to ensure these invariants are not violated.

This differs from e.g. [`UnsafeCell`](../cell/unsafe-cell-struct/unsafe-cell-struct.md) which changes the semantics of a program's compiled
output. A [`Pin<Ptr>`](pin-struct/pin-struct.md) is a handle to a value which we have promised we will not move out of,
but Rust still considers all values themselves to be fundamentally moveable through, *e.g.*
assignment or [`mem::replace`](../mem/replace-function.md).

[^noalias]: There is a bit of nuance here that is still being decided about what the aliasing
semantics of `Pin<&mut T>` should be, but this is true as of today.

### How [`Pin`](pin-struct/pin-struct.md) prevents misuse in safe code

In order to accomplish the goal of pinning the pointee value, [`Pin<Ptr>`](pin-struct/pin-struct.md) restricts access to
the wrapped `Ptr` type in safe code. Specifically, [`Pin`](pin-struct/pin-struct.md) disallows the ability to access
the wrapped pointer in ways that would allow the user to *move* the underlying pointee value or
otherwise re-use that memory for something else without using [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md). For example, a
[`Pin<&mut T>`](pin-struct/pin-struct.md) makes it impossible to obtain the wrapped [`&mut T`](../primitive-types/reference-type/reference-type.md) safely because
through that [`&mut T`](../primitive-types/reference-type/reference-type.md) it would be possible to *move* the underlying value out of
the pointer with [`mem::replace`](../mem/replace-function.md), etc.

As discussed above, this promise must be upheld manually by [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code which interacts
with the [`Pin<Ptr>`](pin-struct/pin-struct.md) so that other [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code can rely on the pointee value being
*un-moved* and valid. Interfaces that operate on values which are in an address-sensitive state
accept an argument like [`Pin<&mut T>`](pin-struct/pin-struct.md) or [`Pin<Box<T>>`](pin-struct/pin-struct.md) to
indicate this contract to the caller.

[As discussed below](the-drop-guarantee.md#subtle-details-and-the-drop-guarantee), opting in to using pinning guarantees in the interface
of an address-sensitive type has consequences for the implementation of some safe traits on
that type as well.

## Fixing `AddrTracker`

The guarantee of a stable address is necessary to make our `AddrTracker` example work. When
`check_for_move` sees a [`Pin<&mut AddrTracker>`](pin-struct/pin-struct.md), it can safely assume that value
will exist at that same address until said value goes out of scope, and thus multiple calls
to it *cannot* panic.

The full example is in [pinning-values-with-pin-ptr-example.rs](../../../assets/core/pinning-values-with-pin-ptr-example.rs), 41 lines.

Note that this invariant is enforced by simply making it impossible to call code that would
perform a move on the pinned value. This is the case since the only way to access that pinned
value is through the pinning [`Pin<&mut T>`](pin-struct/pin-struct.md), which in turn restricts our access.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
