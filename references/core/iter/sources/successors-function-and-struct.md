# `std::iter::successors` and `Successors`: each item from the one before

## `successors`

```rust
pub fn successors<T, F>(first: Option<T>, succ: F) -> Successors<T, F>
where
    F: FnMut(&T) -> Option<T>,
```

`std::iter::successors`, also `core::iter::successors`. Stable since 1.34.0.

Creates an iterator which, starting from an initial item,
computes each successive item from the preceding one.

This iterator stores an optional item (`Option<T>`) and a successor closure (`impl FnMut(&T) -> Option<T>`).
Its `next` method returns the stored optional item and
if it is `Some(val)` calls the stored closure on `&val` to compute and store its successor.
The iterator will apply the closure successively to the stored option's value until the option is `None`.
This also means that once the stored option is `None` it will remain `None`,
as the closure will not be called again, so the created iterator is a [`FusedIterator`](../fused-iterator-trait.md).
The iterator's items will be the initial item and all of its successors as calculated by the successor closure.

```rust
use std::iter::successors;

let powers_of_10 = successors(Some(1_u16), |n| n.checked_mul(10));
assert_eq!(powers_of_10.collect::<Vec<_>>(), &[1, 10, 100, 1_000, 10_000]);
```

## `Successors` struct

```rust
pub struct Successors<T, F> { /* private fields */ }
```

`std::iter::Successors`, also `core::iter::Successors`. Stable since 1.34.0.

An iterator which, starting from an initial item,
computes each successive item from the preceding one.

This `struct` is created by the [`iter::successors()`](#successors) function.
See its documentation for more.

### Trait implementations

```rust
impl<T: Clone, F: Clone> Clone for Successors<T, F>
impl<T, F> Iterator for Successors<T, F> where F: FnMut(&T) -> Option<T>
impl<T, F> FusedIterator for Successors<T, F> where F: FnMut(&T) -> Option<T>
impl<T: Debug, F> Debug for Successors<T, F>
```

Source: [`successors.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/successors.rs#L23).
