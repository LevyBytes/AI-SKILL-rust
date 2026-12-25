# `std::iter::from_fn` and `FromFn`: an iterator from a closure

## `from_fn`

```rust
pub fn from_fn<T, F>(f: F) -> FromFn<F>
where
    F: FnMut() -> Option<T>,
```

`std::iter::from_fn`, also `core::iter::from_fn`. Stable since 1.34.0.

Creates an iterator with the provided closure
`F: FnMut() -> Option<T>` as its [`next`](../iterator-trait/advancing/next.md) method.

The iterator will yield the `T`s returned from the closure.

This allows creating a custom iterator with any behavior
without using the more verbose syntax of creating a dedicated type
and implementing the [`Iterator`](../iterator-trait/iterator-trait-and-item.md) trait for it.

Note that the `FromFn` iterator doesn’t make assumptions about the behavior of the closure,
and therefore conservatively does not implement [`FusedIterator`](../fused-iterator-trait.md),
or override [`Iterator::size_hint()`](../iterator-trait/advancing/size-hint.md) from its default `(0, None)`.

The closure can use captures and its environment to track state across iterations. Depending on
how the iterator is used, this may require specifying the [`move`](../../../std/keywords/move-keyword.md) keyword on the closure.

### Examples

Let’s re-implement the counter iterator from [module-level documentation](../iter-module-and-organization.md):

```rust
let mut count = 0;
let counter = std::iter::from_fn(move || {
    // Increment our count. This is why we started at zero.
    count += 1;

    // Check to see if we've finished counting or not.
    if count < 6 {
        Some(count)
    } else {
        None
    }
});
assert_eq!(counter.collect::<Vec<_>>(), &[1, 2, 3, 4, 5]);
```

## `FromFn` struct

```rust
pub struct FromFn<F>(/* private fields */);
```

`std::iter::FromFn`, also `core::iter::FromFn`. Stable since 1.34.0.

An iterator where each iteration calls the provided closure `F: FnMut() -> Option<T>`.

This `struct` is created by the [`iter::from_fn()`](#from_fn) function.
See its documentation for more.

### Trait implementations

```rust
impl<F: Clone> Clone for FromFn<F>
impl<T, F> Iterator for FromFn<F> where F: FnMut() -> Option<T>
impl<F> Debug for FromFn<F>
```

Source: [`from_fn.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/from_fn.rs#L46).
