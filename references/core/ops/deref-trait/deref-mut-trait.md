# `std::ops::DerefMut` trait

`std::ops::DerefMut`, also `core::ops::DerefMut`.

```rust
pub trait DerefMut: Deref + PointeeSized
```

Stable since 1.0.0; const is nightly-only: `const_convert`.

Used for mutable dereferencing operations, like in `*v = 1;`.

In addition to being used for explicit dereferencing operations with the
(unary) `*` operator in mutable contexts, `DerefMut` is also used implicitly
by the compiler in many circumstances. This mechanism is called
["mutable deref coercion"](#mutable-deref-coercion). In immutable contexts, [`Deref`](deref-trait-and-example.md#deref) is used.

**Warning:** Deref coercion is a powerful language feature which has
far-reaching implications for every type that implements `DerefMut`. The
compiler will silently insert calls to `DerefMut::deref_mut`. For this
reason, one should be careful about implementing `DerefMut` and only do so
when mutable deref coercion is desirable. See [the `Deref` docs](when-to-implement-and-fallibility.md#when-to-implement-deref-or-derefmut)
for advice on when this is typically desirable or undesirable.

Types that implement `DerefMut` or `Deref` are often called "smart
pointers" and the mechanism of deref coercion has been specifically designed
to facilitate the pointer-like behavior that name suggests. Often, the
purpose of a "smart pointer" type is to change the ownership semantics
of a contained value (for example, [`Rc`](../../../alloc/rc/rc-struct/rc-struct.md) or [`Cow`](../../../alloc/cow-enum/cow-enum.md)) or the
storage semantics of a contained value (for example, [`Box`](../../../alloc/boxed/box-struct/box-struct.md)).

## Mutable deref coercion

If `T` implements `DerefMut<Target = U>`, and `v` is a value of type `T`,
then:

* In mutable contexts, `*v` (where `T` is neither a reference nor a raw pointer)
  is equivalent to `*DerefMut::deref_mut(&mut v)`.
* Values of type `&mut T` are coerced to values of type `&mut U`
* `T` implicitly implements all the (mutable) methods of the type `U`.

For more details, visit [the chapter in *The Rust Programming Language*](../../../book/smart-pointers/deref/following-the-reference-to-the-value.md)
as well as the reference sections on [the dereference operator](../../../language/statements-and-expressions/expressions/operator-expressions/the-dereference-operator.md),
[method resolution](../../../language/statements-and-expressions/expressions/method-call-expressions.md) and [type coercions](../../../language/type-system/type-coercions/coercion-sites-in-lets-arguments-and-fields.md).

## Fallibility

**This trait's method should never unexpectedly fail**. Deref coercion means
the compiler will often insert calls to `DerefMut::deref_mut` implicitly.
Failure during dereferencing can be extremely confusing when `DerefMut` is
invoked implicitly. In the majority of uses it should be infallible, though
it may be acceptable to panic if the type is misused through programmer
error, for example.

However, infallibility is not enforced and therefore not guaranteed.
As such, `unsafe` code should not rely on infallibility in general for
soundness.

## Examples

A struct with a single field which is modifiable by dereferencing the
struct.

```rust
use std::ops::{Deref, DerefMut};

struct DerefMutExample<T> {
    value: T
}

impl<T> Deref for DerefMutExample<T> {
    type Target = T;

    fn deref(&self) -> &Self::Target {
        &self.value
    }
}

impl<T> DerefMut for DerefMutExample<T> {
    fn deref_mut(&mut self) -> &mut Self::Target {
        &mut self.value
    }
}

let mut x = DerefMutExample { value: 'a' };
*x = 'b';
assert_eq!('b', x.value);
```

Source: [`deref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/deref.rs#L270).
