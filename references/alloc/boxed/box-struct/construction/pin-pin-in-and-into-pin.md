# `Box`: pinned boxes with `pin`, `pin_in` and `into_pin`

## `pin`

```rust
#[must_use]
pub fn pin(x: T) -> Pin<Box<T>>
```

`impl<T> Box<T>`. Stable since 1.33.0.

Constructs a new `Pin<Box<T>>`. If `T` does not implement [`Unpin`](../../../../core/marker/unpin-trait.md), then
`x` will be pinned in memory and unable to be moved.

Constructing and pinning of the `Box` can also be done in two steps: `Box::pin(x)`
does the same as [`Box::into_pin(Box::new(x))`](#into_pin). Consider using
[`into_pin`](#into_pin) if you already have a `Box<T>`, or if you want to
construct a (pinned) `Box` in a different way than with [`Box::new`](new-and-try-new.md#new).

## `pin_in`

```rust
#[must_use]
pub fn pin_in(x: T, alloc: A) -> Pin<Self>
where
    A: StaticAllocator,
```

`impl<T, A: Allocator> Box<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Pin<Box<T, A>>`. If `T` does not implement [`Unpin`](../../../../core/marker/unpin-trait.md), then
`x` will be pinned in memory and unable to be moved.

Constructing and pinning of the `Box` can also be done in two steps: `Box::pin_in(x, alloc)`
does the same as [`Box::into_pin(Box::new_in(x, alloc))`](#into_pin). Consider using
[`into_pin`](#into_pin) if you already have a `Box<T, A>`, or if you want to
construct a (pinned) `Box` in a different way than with [`Box::new_in`](new-in-try-new-in-and-allocator.md#new_in).

### Examples

```rust
#![feature(allocator_ext)]
use std::alloc::System;

let x = Box::pin_in(1, System);
```

## `into_pin`

```rust
pub fn into_pin(boxed: Self) -> Pin<Self>
where
    A: StaticAllocator,
```

`impl<T: ?Sized, A: Allocator> Box<T, A>`. Stable since 1.63.0.

Converts a `Box<T>` into a `Pin<Box<T>>`. If `T` does not implement [`Unpin`](../../../../core/marker/unpin-trait.md), then
`*boxed` will be pinned in memory and unable to be moved.

This conversion does not allocate on the heap and happens in place.

This is also available via [`From`](../../../../core/convert/from-trait/from-trait-and-method.md).

Constructing and pinning a `Box` with [`Box::into_pin(Box::new(x))`](new-and-try-new.md#new)
can also be written more concisely using [`Box::pin(x)`](#pin).
This `into_pin` method is useful if you already have a `Box<T>`, or you are
constructing a (pinned) `Box` in a different way than with [`Box::new`](new-and-try-new.md#new).

### Notes

It's not recommended that crates add an impl like `From<Box<T>> for Pin<T>`,
as it'll introduce an ambiguity when calling `Pin::from`.
A demonstration of such a poor impl is shown below.

```rust,compile_fail
# use std::pin::Pin;
struct Foo; // A type defined in this crate.
impl From<Box<()>> for Pin<Foo> {
    fn from(_: Box<()>) -> Pin<Foo> {
        Pin::new(Foo)
    }
}

let foo = Box::new(());
let bar = Pin::from(foo);
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L372).
