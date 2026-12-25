# `Copy`: which types can, cannot and should implement it

## When can my type be `Copy`?

A type can implement `Copy` if all of its components implement `Copy`. For example, this
struct can be `Copy`:

```rust
# #[allow(dead_code)]
#[derive(Copy, Clone)]
struct Point {
   x: i32,
   y: i32,
}
```

A struct can be `Copy`, and [`i32`](../../primitive-types/integer-types/signed-types.md) is `Copy`, therefore `Point` is eligible to be `Copy`.
By contrast, consider

```rust
# #![allow(dead_code)]
# struct Point;
struct PointList {
    points: Vec<Point>,
}
```

The struct `PointList` cannot implement `Copy`, because [`Vec<T>`](../../../alloc/vec/vec-struct/vec-struct.md) is not `Copy`. If we
attempt to derive a `Copy` implementation, we'll get an error:

```text
the trait `Copy` cannot be implemented for this type; field `points` does not implement `Copy`
```

Shared references (`&T`) are also `Copy`, so a type can be `Copy`, even when it holds
shared references of types `T` that are *not* `Copy`. Consider the following struct,
which can implement `Copy`, because it only holds a *shared reference* to our non-`Copy`
type `PointList` from above:

```rust
# #![allow(dead_code)]
# struct PointList;
#[derive(Copy, Clone)]
struct PointListWrapper<'a> {
    point_list_ref: &'a PointList,
}
```

## When *can't* my type be `Copy`?

Some types can't be copied safely. For example, copying `&mut T` would create an aliased
mutable reference. Copying [`String`](../../../alloc/string/string-struct/string-struct.md) would duplicate responsibility for managing the
[`String`](../../../alloc/string/string-struct/string-struct.md)'s buffer, leading to a double free.

Generalizing the latter case, any type implementing [`Drop`](../../ops/drop-trait/drop-trait.md) can't be `Copy`, because it's
managing some resource besides its own [`size_of::<T>`](../../mem/size-of-function.md) bytes.

If you try to implement `Copy` on a struct or enum containing non-`Copy` data, you will get
the error [E0204](../../../error-codes/traits/e0204.md).

## When *should* my type be `Copy`?

Generally speaking, if your type _can_ implement `Copy`, it should. Keep in mind, though,
that implementing `Copy` is part of the public API of your type. If the type might become
non-`Copy` in the future, it could be prudent to omit the `Copy` implementation now, to
avoid a breaking API change.

## Additional implementors

In addition to the [implementors listed below](copy-trait.md),
the following types also implement `Copy`:

* Function item types (i.e., the distinct types defined for each function)
* Function pointer types (e.g., `fn() -> i32`)
* Closure types, if they capture no value from the environment
  or if all such captured values implement `Copy` themselves.
  Note that variables captured by shared reference always implement `Copy`
  (even if the referent doesn't),
  while variables captured by mutable reference never implement `Copy`.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L454).
