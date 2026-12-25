# `std::iter::Flatten` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Flatten<I: Iterator<Item: IntoIterator>> { /* private fields */ }
```

`std::iter::Flatten`, also `core::iter::Flatten`. Stable since 1.29.0.

An iterator that flattens one level of nesting in an iterator of things
that can be turned into iterators.

This `struct` is created by the [`flatten`](../iterator-trait/adapting/flatten.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## `Default` for `Flatten<I>`

```rust
impl<I> Default for Flatten<I> where I: Default + Iterator<Item: IntoIterator> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates a `Flatten` iterator from the default value of `I`.

```rust
# use core::slice;
# use std::iter::Flatten;
let iter: Flatten<slice::Iter<'_, [u8; 4]>> = Default::default();
assert_eq!(iter.count(), 0);
```

## Trait implementations

```rust
impl<I, U> Debug for Flatten<I> where I: Debug + Iterator<Item: IntoIterator<IntoIter = U, Item = U::Item>>, U: Debug + Iterator
impl<I, U> Clone for Flatten<I> where I: Clone + Iterator<Item: IntoIterator<IntoIter = U, Item = U::Item>>, U: Clone + Iterator
impl<I, U> Iterator for Flatten<I> where I: Iterator<Item: IntoIterator<IntoIter = U, Item = U::Item>>, U: Iterator
impl<I, U> DoubleEndedIterator for Flatten<I> where I: DoubleEndedIterator<Item: IntoIterator<IntoIter = U, Item = U::Item>>, U: DoubleEndedIterator
impl<I, U> FusedIterator for Flatten<I> where I: FusedIterator<Item: IntoIterator<IntoIter = U, Item = U::Item>>, U: Iterator
impl<I> TrustedLen for Flatten<I> where I: Iterator<Item: IntoIterator>, FlattenCompat<I, <I::Item as IntoIterator>::IntoIter>: TrustedLen
impl<I> Default for Flatten<I> where I: Default + Iterator<Item: IntoIterator>
```

Source: [`flatten.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/flatten.rs#L184).
