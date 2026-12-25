# `std::ops::Deref` trait with `Target`, `deref` and an example

## `std::ops::Deref` trait

```rust
pub trait Deref: PointeeSized
```

`std::ops::Deref`, also `core::ops::Deref`.

Stable since 1.0.0; const is nightly-only: `const_convert`.

Used for immutable dereferencing operations, like `*v`.

In addition to being used for explicit dereferencing operations with the
(unary) `*` operator in immutable contexts, `Deref` is also used implicitly
by the compiler in many circumstances. This mechanism is called
["`Deref` coercion"](deref-coercion.md#deref-coercion). In mutable contexts, [`DerefMut`](deref-mut-trait.md) is used and
mutable deref coercion similarly occurs.

**Warning:** Deref coercion is a powerful language feature which has
far-reaching implications for every type that implements `Deref`. The
compiler will silently insert calls to `Deref::deref`. For this reason, one
should be careful about implementing `Deref` and only do so when deref
coercion is desirable. See [below](when-to-implement-and-fallibility.md#when-to-implement-deref-or-derefmut) for advice on when this is
typically desirable or undesirable.

Types that implement `Deref` or `DerefMut` are often called "smart
pointers" and the mechanism of deref coercion has been specifically designed
to facilitate the pointer-like behavior that name suggests. Often, the
purpose of a "smart pointer" type is to change the ownership semantics
of a contained value (for example, [`Rc`](../../../alloc/rc/rc-struct/rc-struct.md) or [`Cow`](../../../alloc/cow-enum/cow-enum.md)) or the
storage semantics of a contained value (for example, [`Box`](../../../alloc/boxed/box-struct/box-struct.md)).

## `Target`

```rust
type Target: ?Sized
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

The resulting type after dereferencing.

## `deref`

```rust
#[must_use]
fn deref(&self) -> &Self::Target
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

Dereferences the value.

## Examples

A struct with a single field which is accessible by dereferencing the
struct.

```rust
use std::ops::Deref;

struct DerefExample<T> {
    value: T
}

impl<T> Deref for DerefExample<T> {
    type Target = T;

    fn deref(&self) -> &Self::Target {
        &self.value
    }
}

let x = DerefExample { value: 'a' };
assert_eq!('a', *x);
```

Source: [`deref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/deref.rs#L139).
