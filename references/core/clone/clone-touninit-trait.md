# `std::clone::CloneToUninit` trait

`std::clone::CloneToUninit`, also `core::clone::CloneToUninit`.

```rust
pub unsafe trait CloneToUninit
```

Nightly-only: `clone_to_uninit`.

A generalization of [`Clone`](clone-trait/clone-trait-and-additional-implementors.md) to [dynamically-sized types](../../language/type-system/dynamically-sized-types.md) stored in arbitrary containers.

This trait is implemented for all types implementing [`Clone`](clone-trait/clone-trait-and-additional-implementors.md), [slices](../primitive-types/slice-type/slice-type.md) of all
such types, and other dynamically-sized types in the standard library.
You may also implement this trait to enable cloning custom DSTs
(structures containing dynamically-sized fields), or use it as a supertrait to enable
cloning a [trait object](../../language/type-system/types/trait-objects.md).

This trait is normally used via operations on container types which support DSTs,
so you should not typically need to call `.clone_to_uninit()` explicitly except when
implementing such a container or otherwise performing explicit management of an allocation,
or when implementing `CloneToUninit` itself.

## Safety

Implementations must ensure that when `.clone_to_uninit(dest)` returns normally rather than
panicking, it always leaves `*dest` initialized as a valid value of type `Self`.

## Examples

If you are defining a trait, you can add `CloneToUninit` as a supertrait to enable cloning of
`dyn` values of your trait:

```rust
#![feature(clone_to_uninit)]
use std::rc::Rc;

trait Foo: std::fmt::Debug + std::clone::CloneToUninit {
    fn modify(&mut self);
    fn value(&self) -> i32;
}

impl Foo for i32 {
    fn modify(&mut self) {
        *self *= 10;
    }
    fn value(&self) -> i32 {
        *self
    }
}

let first: Rc<dyn Foo> = Rc::new(1234);

let mut second = first.clone();
Rc::make_mut(&mut second).modify(); // make_mut() will call clone_to_uninit()

assert_eq!(first.value(), 1234);
assert_eq!(second.value(), 12340);
```

The following is an example of implementing `CloneToUninit` for a custom DST.
(It is essentially a limited form of what `derive(CloneToUninit)` would do,
if such a derive macro existed.)

The full example is in [clone-touninit-trait-example.rs](../../../assets/core/clone-touninit-trait-example.rs), 64 lines.

## See Also

* [`Clone::clone_from`](clone-trait/clone-and-clone-from.md#clone_from) is a safe function which may be used instead when [`Self: Sized`](../marker/sized-meta-sized-and-pointee-sized-traits.md)
  and the destination is already initialized; it may be able to reuse allocations owned by
  the destination, whereas `clone_to_uninit` cannot, since its destination is assumed to be
  uninitialized.
* [`ToOwned`](../../alloc/borrow-module-and-to-owned.md), which allocates a new destination container.

Source: [`clone.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/clone.rs#L608).
