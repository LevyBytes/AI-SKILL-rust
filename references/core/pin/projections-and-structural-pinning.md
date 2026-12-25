# `std::pin`: projections, and deciding whether a field is structurally pinned

## Projections and Structural Pinning

With ordinary structs, it is natural that we want to add *projection* methods that allow
borrowing one or more of the inner fields of a struct when the caller has access to a
borrow of the whole struct:

```rust
# struct Field;
struct Struct {
    field: Field,
    // ...
}

impl Struct {
    fn field(&mut self) -> &mut Field { &mut self.field }
}
```

When working with address-sensitive types, it's not obvious what the signature of these
functions should be. If `field` takes [`self: Pin<&mut Struct>`](pin-struct/pin-struct.md), should it
return [`&mut Field`](../primitive-types/reference-type/reference-type.md) or [`Pin<&mut Field>`](pin-struct/pin-struct.md)? This question also arises with
`enum`s and wrapper types like [`Vec<T>`](../../alloc/vec/vec-struct/vec-struct.md), [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md), and [`RefCell<T>`](../cell/ref-cell-struct/ref-cell-struct.md). (This question
applies just as well to shared references, but we'll examine the more common case of mutable
references for illustration)

It turns out that it's up to the author of `Struct` to decide which type the "projection"
should produce. The choice must be *consistent* though: if a pin is projected to a field
in one place, then it should very likely not be exposed elsewhere without projecting the
pin.

As the author of a data structure, you get to decide for each field whether pinning
"propagates" to this field or not. Pinning that propagates is also called "structural",
because it follows the structure of the type.

This choice depends on what guarantees you need from the field for your [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code to work.
If the field is itself address-sensitive, or participates in the parent struct's address
sensitivity, it will need to be structurally pinned.

A useful test is if [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code that consumes [`Pin<&mut Struct>`](pin-struct/pin-struct.md)
also needs to take note of the address of the field itself, it may be evidence that that field
is structurally pinned. Unfortunately, there are no hard-and-fast rules.

## Structural Pinning examples

For a type like [`Vec<T>`](../../alloc/vec/vec-struct/vec-struct.md), both possibilities (structural pinning or not) make
sense. A [`Vec<T>`](../../alloc/vec/vec-struct/vec-struct.md) with structural pinning could have `get_pin`/`get_pin_mut`
methods to get pinning references to elements. However, it could *not* allow calling
[`pop`](../../alloc/vec/vec-struct/removing-elements/pop-and-pop-if.md#pop) on a pinned [`Vec<T>`](../../alloc/vec/vec-struct/vec-struct.md) because that would move the (structurally
pinned) contents! Nor could it allow [`push`](../../alloc/vec/vec-struct/adding-elements/push-and-push-mut.md#push), which might reallocate and thus also
move the contents.

A [`Vec<T>`](../../alloc/vec/vec-struct/vec-struct.md) without structural pinning could
[`impl<T> Unpin for Vec<T>`](../marker/unpin-trait.md), because the contents are never pinned
and the [`Vec<T>`](../../alloc/vec/vec-struct/vec-struct.md) itself is fine with being moved as well.
At that point pinning just has no effect on the vector at all.

In the standard library, pointer types generally do not have structural pinning,
and thus they do not offer pinning projections. This is why [`Box<T>: Unpin`](../../alloc/boxed/box-struct/box-struct.md)
holds for all `T`. It makes sense to do this for pointer types, because moving the
[`Box<T>`](../../alloc/boxed/box-struct/box-struct.md) does not actually move the `T`: the [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md) can be freely
movable (aka [`Unpin`](../marker/unpin-trait.md)) even if the `T` is not. In fact, even [`Pin<Box<T>>`](pin-struct/pin-struct.md) and
[`Pin<&mut T>`](pin-struct/pin-struct.md) are always [`Unpin`](../marker/unpin-trait.md) themselves, for the same reason:
their contents (the `T`) are pinned, but the pointers themselves can be moved without moving
the pinned data. For both [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md) and [`Pin<Box<T>>`](pin-struct/pin-struct.md),
whether the content is pinned is entirely independent of whether the
pointer is pinned, meaning pinning is *not* structural.

When implementing a [`Future`](../future/future-trait.md) combinator, you will usually need structural pinning
for the nested futures, as you need to get pinning ([`Pin`](pin-struct/pin-struct.md)-wrapped) references to them to
call [`poll`](../future/future-poll.md). But if your combinator contains any other data that does not need to be pinned,
you can make those fields not structural and hence freely access them with a
mutable reference even when you just have [`Pin<&mut Self>`](pin-struct/pin-struct.md)
(such as in your own [`poll`](../future/future-poll.md) implementation).

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
