# `std::pin::pin` macro and its basic usage

## `std::pin::pin` macro

```rust
pub macro pin($value:expr $(,)?) {
    ...
}
```

`std::pin::pin`, also `core::pin::pin`. Stable since 1.68.0.

Constructs a [`Pin<&mut T>`](pin-struct/pin-struct.md), by pinning a `value: T` locally.

Unlike [`Box::pin`](../../alloc/boxed/box-struct/construction/pin-pin-in-and-into-pin.md#pin), this does not create a new heap allocation. As explained
below, the element might still end up on the heap however.

The local pinning performed by this macro is usually dubbed "stack"-pinning.
Outside of `async` contexts locals do indeed get stored on the stack. In
`async` functions or blocks however, any locals crossing an `.await` point
are part of the state captured by the `Future`, and will use the storage of
those. That storage can either be on the heap or on the stack. Therefore,
local pinning is a more accurate term.

If the type of the given value does not implement [`Unpin`](../marker/unpin-trait.md), then this macro
pins the value in memory in a way that prevents moves. On the other hand,
if the type does implement [`Unpin`](../marker/unpin-trait.md), [`Pin<&mut T>`](pin-struct/pin-struct.md) behaves
like [`&mut T`](../primitive-types/reference-type/reference-type.md), and operations such as
[`mem::replace()`](../mem/replace-function.md) or [`mem::take()`](../mem/take-function.md)
will allow moves of the value.
See [the `Unpin` section of the `pin` module](unpin.md#unpin) for details.

## Basic usage

```rust
# use core::marker::PhantomPinned as Foo;
use core::pin::{pin, Pin};

fn stuff(foo: Pin<&mut Foo>) {
    // …
    # let _ = foo;
}

let pinned_foo = pin!(Foo { /* … */ });
stuff(pinned_foo);
// or, directly:
stuff(pin!(Foo { /* … */ }));
```

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L2145).
