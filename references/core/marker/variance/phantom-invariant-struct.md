# `std::marker::PhantomInvariant` struct

```rust
#[repr(transparent)]
pub struct PhantomInvariant<T>(/* private fields */)
where
    T: ?Sized,;
```

`std::marker::PhantomInvariant`, also `core::marker::PhantomInvariant`. Nightly-only: `phantom_variance_markers`.

Zero-sized type used to mark a type parameter as invariant.

Types that are both passed as an argument _and_ used as part of the return value from a
function are invariant. See [the reference](../../../language/type-system/variance.md) for more information.

## Layout

For all `T`, the following are guaranteed:

* `size_of::<PhantomInvariant<T>>() == 0`
* `align_of::<PhantomInvariant<T>>() == 1`

## `new`

```rust
pub const fn new() -> Self
```

`impl<T> PhantomInvariant<T> where T: ?Sized`. Nightly-only: `phantom_variance_markers`.

Constructs a new instance of the variance marker.

## Trait implementations

```rust
impl<T> Variance for PhantomInvariant<T> where T: ?Sized
impl<T> Default for PhantomInvariant<T> where T: ?Sized
impl<T> Debug for PhantomInvariant<T> where T: ?Sized
impl<T> Clone for PhantomInvariant<T> where T: ?Sized
impl<T> Copy for PhantomInvariant<T> where T: ?Sized
impl<T> PartialEq for PhantomInvariant<T> where T: ?Sized
impl<T> Eq for PhantomInvariant<T> where T: ?Sized
impl<T> PartialOrd for PhantomInvariant<T> where T: ?Sized
impl<T> Ord for PhantomInvariant<T> where T: ?Sized
impl<T> Hash for PhantomInvariant<T> where T: ?Sized
```

Source: [`variance.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker/variance.rs#L182).
