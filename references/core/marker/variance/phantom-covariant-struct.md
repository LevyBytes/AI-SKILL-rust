# `std::marker::PhantomCovariant` struct

```rust
#[repr(transparent)]
pub struct PhantomCovariant<T>(/* private fields */)
where
    T: ?Sized,;
```

`std::marker::PhantomCovariant`, also `core::marker::PhantomCovariant`. Nightly-only: `phantom_variance_markers`.

Zero-sized type used to mark a type parameter as covariant.

Types used as part of the return value from a function are covariant. If the type is _also_
passed as a parameter then it is [invariant](phantom-invariant-struct.md). See [the reference](../../../language/type-system/variance.md) for
more information.

Note: If `T` is otherwise contravariant or invariant, the resulting type is invariant.

## Layout

For all `T`, the following are guaranteed:

* `size_of::<PhantomCovariant<T>>() == 0`
* `align_of::<PhantomCovariant<T>>() == 1`

## `new`

```rust
pub const fn new() -> Self
```

`impl<T> PhantomCovariant<T> where T: ?Sized`. Nightly-only: `phantom_variance_markers`.

Constructs a new instance of the variance marker.

## Trait implementations

```rust
impl<T> Variance for PhantomCovariant<T> where T: ?Sized
impl<T> Default for PhantomCovariant<T> where T: ?Sized
impl<T> Debug for PhantomCovariant<T> where T: ?Sized
impl<T> Clone for PhantomCovariant<T> where T: ?Sized
impl<T> Copy for PhantomCovariant<T> where T: ?Sized
impl<T> PartialEq for PhantomCovariant<T> where T: ?Sized
impl<T> Eq for PhantomCovariant<T> where T: ?Sized
impl<T> PartialOrd for PhantomCovariant<T> where T: ?Sized
impl<T> Ord for PhantomCovariant<T> where T: ?Sized
impl<T> Hash for PhantomCovariant<T> where T: ?Sized
```

Source: [`variance.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker/variance.rs#L182).
