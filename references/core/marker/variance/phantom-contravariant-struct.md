# `std::marker::PhantomContravariant` struct

```rust
#[repr(transparent)]
pub struct PhantomContravariant<T>(/* private fields */)
where
    T: ?Sized,;
```

`std::marker::PhantomContravariant`, also `core::marker::PhantomContravariant`. Nightly-only: `phantom_variance_markers`.

Zero-sized type used to mark a type parameter as contravariant.

Types passed as arguments to a function are contravariant. If the type is _also_ part of the
return value from a function then it is [invariant](phantom-invariant-struct.md). See [the
reference](../../../language/type-system/variance.md) for more information.

Note: If `T` is otherwise covariant or invariant, the resulting type is invariant.

## Layout

For all `T`, the following are guaranteed:

* `size_of::<PhantomContravariant<T>>() == 0`
* `align_of::<PhantomContravariant<T>>() == 1`

## `new`

```rust
pub const fn new() -> Self
```

`impl<T> PhantomContravariant<T> where T: ?Sized`. Nightly-only: `phantom_variance_markers`.

Constructs a new instance of the variance marker.

## Trait implementations

```rust
impl<T> Variance for PhantomContravariant<T> where T: ?Sized
impl<T> Default for PhantomContravariant<T> where T: ?Sized
impl<T> Debug for PhantomContravariant<T> where T: ?Sized
impl<T> Clone for PhantomContravariant<T> where T: ?Sized
impl<T> Copy for PhantomContravariant<T> where T: ?Sized
impl<T> PartialEq for PhantomContravariant<T> where T: ?Sized
impl<T> Eq for PhantomContravariant<T> where T: ?Sized
impl<T> PartialOrd for PhantomContravariant<T> where T: ?Sized
impl<T> Ord for PhantomContravariant<T> where T: ?Sized
impl<T> Hash for PhantomContravariant<T> where T: ?Sized
```

Source: [`variance.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker/variance.rs#L182).
