# `std::pin`: types that are `Unpin`

## [`Unpin`](../marker/unpin-trait.md)

The vast majority of Rust types have no address-sensitive states. These types
implement the [`Unpin`](../marker/unpin-trait.md) auto-trait, which cancels the restrictive effects of
[`Pin`](pin-struct/pin-struct.md) when the *pointee* type `T` is [`Unpin`](../marker/unpin-trait.md). When [`T: Unpin`](../marker/unpin-trait.md),
[`Pin<Box<T>>`](pin-struct/pin-struct.md) functions identically to a non-pinning [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md); similarly,
[`Pin<&mut T>`](pin-struct/pin-struct.md) would impose no additional restrictions above a regular
[`&mut T`](../primitive-types/reference-type/reference-type.md).

The idea of this trait is to alleviate the reduced ergonomics of APIs that require the use
of [`Pin`](pin-struct/pin-struct.md) for soundness for some types, but which also want to be used by other types that
don't care about pinning. The prime example of such an API is [`Future::poll`](../future/future-poll.md). There are many
[`Future`](../future/future-trait.md) types that don't care about pinning. These futures can implement [`Unpin`](../marker/unpin-trait.md) and
therefore get around the pinning related restrictions in the API, while still allowing the
subset of [`Future`](../future/future-trait.md)s which *do* require pinning to be implemented soundly.

Note that the interaction between a [`Pin<Ptr>`](pin-struct/pin-struct.md) and [`Unpin`](../marker/unpin-trait.md) is through the type of the
**pointee** value, [`<Ptr as Deref>::Target`](../ops/deref-trait/deref-trait-and-example.md#target). Whether the `Ptr` type itself
implements [`Unpin`](../marker/unpin-trait.md) does not affect the behavior of a [`Pin<Ptr>`](pin-struct/pin-struct.md). For example, whether or not
[`Box`](../../alloc/boxed/box-struct/box-struct.md) is [`Unpin`](../marker/unpin-trait.md) has no effect on the behavior of [`Pin<Box<T>>`](pin-struct/pin-struct.md), because
`T` is the type of the pointee value, not [`Box`](../../alloc/boxed/box-struct/box-struct.md). So, whether `T` implements [`Unpin`](../marker/unpin-trait.md) is
the thing that will affect the behavior of the [`Pin<Box<T>>`](pin-struct/pin-struct.md).

Builtin types that are [`Unpin`](../marker/unpin-trait.md) include all of the primitive types, like [`bool`](../primitive-types/bool-type/bool-type.md), [`i32`](../primitive-types/integer-types/signed-types.md),
and [`f32`](../primitive-types/float-types/f32-type.md), references ([`&T`](../primitive-types/reference-type/reference-type.md) and [`&mut T`](../primitive-types/reference-type/reference-type.md)), etc., as well as many
core and standard library types like [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md), [`String`](../../alloc/string/string-struct/string-struct.md), and more.
These types are marked [`Unpin`](../marker/unpin-trait.md) because they do not have an address-sensitive state like the
ones we discussed above. If they did have such a state, those parts of their interface would be
unsound without being expressed through pinning, and they would then need to not
implement [`Unpin`](../marker/unpin-trait.md).

The compiler is free to take the conservative stance of marking types as [`Unpin`](../marker/unpin-trait.md) so long as
all of the types that compose its fields are also [`Unpin`](../marker/unpin-trait.md). This is because if a type
implements [`Unpin`](../marker/unpin-trait.md), then it is unsound for that type's implementation to rely on
pinning-related guarantees for soundness, *even* when viewed through a "pinning" pointer! It is
the responsibility of the implementor of a type that relies upon pinning for soundness to
ensure that type is *not* marked as [`Unpin`](../marker/unpin-trait.md) by adding [`PhantomPinned`](../marker/phantom-pinned-struct.md) field. This is
exactly what we did with our `AddrTracker` example above. Without doing this, you *must not*
rely on pinning-related guarantees to apply to your type!

If you really need to pin a value of a foreign or built-in type that implements [`Unpin`](../marker/unpin-trait.md),
you'll need to create your own wrapper type around the [`Unpin`](../marker/unpin-trait.md) type you want to pin and then
opt-out of [`Unpin`](../marker/unpin-trait.md) using [`PhantomPinned`](../marker/phantom-pinned-struct.md).

Exposing access to the inner field which you want to remain pinned must then be carefully
considered as well! Remember, exposing a method that gives access to a
[`Pin<&mut InnerT>`](pin-struct/pin-struct.md) where [`InnerT: Unpin`](../marker/unpin-trait.md) would allow safe code to
trivially move the inner value out of that pinning pointer, which is precisely what you're
seeking to prevent! Exposing a field of a pinned value through a pinning pointer is called
"projecting" a pin, and the more general case of deciding in which cases a pin should be able
to be projected or not is called "structural pinning." We will go into more detail about this
[below](projections-and-structural-pinning.md#projections-and-structural-pinning).

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
