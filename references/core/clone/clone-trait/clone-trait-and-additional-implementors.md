# `std::clone::Clone` trait and its built-in implementors

## `core::clone::Clone` trait

```rust
pub trait Clone: Sized
```

`std::clone::Clone`, also `core::clone::Clone`.

Stable since 1.0.0; const is nightly-only: `const_clone`.

A common trait that allows explicit creation of a duplicate value.

Calling [`clone`](clone-and-clone-from.md#clone) always produces a new value.
However, for types that are references to other data (such as smart pointers or references),
the new value may still point to the same underlying data, rather than duplicating it.
See [`Clone::clone`](clone-and-clone-from.md#clone) for more details.

This distinction is especially important when using `#[derive(Clone)]` on structs containing
smart pointers like `Arc<Mutex<T>>` - the cloned struct will share mutable state with the
original.

Differs from [`Copy`](../../marker/copy-trait/copy-trait.md) in that [`Copy`](../../marker/copy-trait/copy-trait.md) is implicit and an inexpensive bit-wise copy, while
`Clone` is always explicit and may or may not be expensive. [`Copy`](../../marker/copy-trait/copy-trait.md) has no methods, so you
cannot change its behavior, but when implementing `Clone`, the `clone` method you provide
may run arbitrary code.

Since `Clone` is a supertrait of [`Copy`](../../marker/copy-trait/copy-trait.md), any type that implements `Copy` must also implement
`Clone`.

### Implementation for `&mut T`

```rust
impl<T: PointeeSized> !Clone for &mut T
```

Stable since 1.0.0.

Shared references can be cloned, but mutable references *cannot*!

### Implementation for `&T`

```rust
impl<T: PointeeSized> Clone for &T
```

Stable since 1.0.0; const is nightly-only: `const_clone`.

Shared references can be cloned, but mutable references *cannot*!

## Additional implementors

In addition to the implementors listed below,
the following types also implement `Clone`:

* Function item types (i.e., the distinct types defined for each function)
* Function pointer types (e.g., `fn() -> i32`)
* Closure types, if they capture no value from the environment
  or if all such captured values implement `Clone` themselves.
  Note that variables captured by shared reference always implement `Clone`
  (even if the referent doesn't),
  while variables captured by mutable reference never implement `Clone`.

Source: [`clone.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/clone.rs#L194).
