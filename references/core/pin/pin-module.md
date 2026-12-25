# `std::pin` module: what pinning guarantees

Module `std::pin`, also `core::pin`.

Stable since 1.33.0.

Types that pin data to a location in memory.

It is sometimes useful to be able to rely upon a certain value not being able to *move*,
in the sense that its address in memory cannot change. This is useful especially when there
are one or more [*pointers*](../primitive-types/pointer-type/pointer-type.md) pointing at that value. The ability to rely on this
guarantee that the value a [pointer](../primitive-types/pointer-type/pointer-type.md) is pointing at (its **pointee**) will

1. Not be *moved* out of its memory location
2. More generally, remain *valid* at that same memory location

is called "pinning." We would say that a value which satisfies these guarantees has been
"pinned," in that it has been permanently (until the end of its lifespan) attached to its
location in memory, as though pinned to a pinboard. Pinning a value is an incredibly useful
building block for [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code to be able to reason about whether a raw pointer to the
pinned value is still valid. [As we'll see later](the-drop-guarantee.md#subtle-details-and-the-drop-guarantee), once a value is pinned,
it is necessarily valid at its memory location until the end of its lifespan. This concept
of "pinning" is necessary to implement safe interfaces on top of things like self-referential
types and intrusive data structures which cannot currently be modeled in fully safe Rust using
only borrow-checked [references](../primitive-types/reference-type/reference-type.md).

"Pinning" allows us to put a *value* which exists at some location in memory into a state where
safe code cannot *move* that value to a different location in memory or otherwise invalidate it
at its current location (unless it implements [`Unpin`](../marker/unpin-trait.md), which we will
[talk about below](unpin.md#unpin)). Anything that wants to interact with the pinned value in a way
that has the potential to violate these guarantees must promise that it will not actually
violate them, using the [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) keyword to mark that such a promise is upheld by the user
and not the compiler. In this way, we can allow other [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code to rely on any pointers
that point to the pinned value to be valid to dereference while it is pinned.

Note that as long as you don't use [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md), it's impossible to create or misuse a pinned
value in a way that is unsound. See the documentation of [`Pin<Ptr>`](pin-struct/pin-struct.md) for more
information on the practicalities of how to pin a value and how to use that pinned value from a
user's perspective without using [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md).

The rest of this documentation is intended to be the source of truth for users of [`Pin<Ptr>`](pin-struct/pin-struct.md)
that are implementing the [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) pieces of an interface that relies on pinning for validity;
users of [`Pin<Ptr>`](pin-struct/pin-struct.md) in safe code do not need to read it in detail.

There are several sections to this documentation:

* [What is "*moving*"?](what-moving-and-pinning-mean.md#what-is-moving)
* [What is "pinning"?](what-moving-and-pinning-mean.md#what-is-pinning)
* [Address sensitivity, AKA "when do we need pinning?"](address-sensitive-values.md#address-sensitive-values-aka-when-we-need-pinning)
* [Examples of types with address-sensitive states](examples-of-address-sensitive-types.md#examples-of-address-sensitive-types)
  * [Self-referential struct](examples-of-address-sensitive-types.md#a-self-referential-struct)
  * [Intrusive, doubly-linked list](examples-of-address-sensitive-types.md#an-intrusive-doubly-linked-list)
* [Subtle details and the `Drop` guarantee](the-drop-guarantee.md#subtle-details-and-the-drop-guarantee)

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
