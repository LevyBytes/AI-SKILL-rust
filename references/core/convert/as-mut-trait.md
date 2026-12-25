# `std::convert::AsMut` trait

`std::convert::AsMut`, also `core::convert::AsMut`.

```rust
pub trait AsMut<T: PointeeSized>: PointeeSized
```

Stable since 1.0.0; const is nightly-only: `const_convert`.

Used to do a cheap mutable-to-mutable reference conversion.

This trait is similar to [`AsRef`](as-ref-trait/as-ref-trait-and-method.md) but used for converting between mutable
references. If you need to do a costly conversion it is better to
implement [`From`](from-trait/from-trait-and-method.md#from) with type `&mut T` or write a custom function.

**Note: This trait must not fail**. If the conversion can fail, use a
dedicated method which returns an [`Option<T>`](../option/option-enum/option-enum.md) or a [`Result<T, E>`](../result/result-enum/result-enum.md).

## Generic Implementations

`AsMut` auto-dereferences if the inner type is a mutable reference
(e.g.: `foo.as_mut()` will work the same if `foo` has type `&mut Foo` or `&mut &mut Foo`).

Note that due to historic reasons, the above currently does not hold generally for all
[mutably dereferenceable types](../ops/deref-trait/deref-mut-trait.md), e.g. `foo.as_mut()` will *not* work the same as
`Box::new(foo).as_mut()`. Instead, many smart pointers provide an `as_mut` implementation which
simply returns a reference to the [pointed-to value](../ops/deref-trait/deref-trait-and-example.md#target) (but do not perform a cheap
reference-to-reference conversion for that value). However, [`AsMut::as_mut`](as-mut-method.md) should not be
used for the sole purpose of mutable dereferencing; instead ['`Deref` coercion'](../ops/deref-trait/deref-mut-trait.md#mutable-deref-coercion) can be used:

```rust
let mut x = Box::new(5i32);
// Avoid this:
// let y: &mut i32 = x.as_mut();
// Better just write:
let y: &mut i32 = &mut x;
```

Types which implement [`DerefMut`](../ops/deref-trait/deref-mut-trait.md) should consider to add an implementation of `AsMut<T>` as
follows:

```rust
# use core::ops::{Deref, DerefMut};
# struct SomeType;
# impl Deref for SomeType {
#     type Target = [u8];
#     fn deref(&self) -> &[u8] {
#         &[]
#     }
# }
# impl DerefMut for SomeType {
#     fn deref_mut(&mut self) -> &mut [u8] {
#         &mut []
#     }
# }
impl<T> AsMut<T> for SomeType
where
    <SomeType as Deref>::Target: AsMut<T>,
{
    fn as_mut(&mut self) -> &mut T {
        self.deref_mut().as_mut()
    }
}
```

## Reflexivity

Ideally, `AsMut` would be reflexive, i.e. there would be an `impl<T: ?Sized> AsMut<T> for T`
with [`as_mut`](as-mut-method.md) simply returning its argument unchanged.
Such a blanket implementation is currently *not* provided due to technical restrictions of
Rust's type system (it would be overlapping with another existing blanket implementation for
`&mut T where T: AsMut<U>` which allows `AsMut` to auto-dereference, see "Generic
Implementations" above).

A trivial implementation of `AsMut<T> for T` must be added explicitly for a particular type `T`
where needed or desired. Note, however, that not all types from `std` contain such an
implementation, and those cannot be added by external code due to orphan rules.

## Examples

Using `AsMut` as trait bound for a generic function, we can accept all mutable references that
can be converted to type `&mut T`. Unlike [dereference](../ops/deref-trait/deref-mut-trait.md), which has a single [target type](../ops/deref-trait/deref-trait-and-example.md#target),
there can be multiple implementations of `AsMut` for a type. In particular, `Vec<T>` implements
both `AsMut<Vec<T>>` and `AsMut<[T]>`.

In the following, the example functions `caesar` and `null_terminate` provide a generic
interface which works with any type that can be converted by cheap mutable-to-mutable conversion
into a byte slice (`[u8]`) or a byte vector (`Vec<u8>`), respectively.

The full example is in [as-mut-trait-example.rs](../../../assets/core/as-mut-trait-example.rs), 47 lines.

Note, however, that APIs don't need to be generic. In many cases taking a `&mut [u8]` or
`&mut Vec<u8>`, for example, is the better choice (callers need to pass the correct type then).

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L372).
