# `std::iter::FlatMap` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct FlatMap<I, U: IntoIterator, F> { /* private fields */ }
```

`std::iter::FlatMap`, also `core::iter::FlatMap`. Stable since 1.0.0.

An iterator that maps each element to an iterator, and yields the elements
of the produced iterators.

This `struct` is created by [`Iterator::flat_map`](../iterator-trait/adapting/flat-map.md). See its documentation
for more.

## Trait implementations

```rust
impl<I: Clone, U, F: Clone> Clone for FlatMap<I, U, F> where U: Clone + IntoIterator<IntoIter: Clone>
impl<I: Debug, U, F> Debug for FlatMap<I, U, F> where U: IntoIterator<IntoIter: Debug>
impl<I: Iterator, U: IntoIterator, F> Iterator for FlatMap<I, U, F> where F: FnMut(I::Item) -> U
impl<I: DoubleEndedIterator, U, F> DoubleEndedIterator for FlatMap<I, U, F> where F: FnMut(I::Item) -> U, U: IntoIterator<IntoIter: DoubleEndedIterator>
impl<I, U, F> FusedIterator for FlatMap<I, U, F> where I: FusedIterator, U: IntoIterator, F: FnMut(I::Item) -> U
impl<I, U, F> TrustedLen for FlatMap<I, U, F> where I: Iterator, U: IntoIterator, F: FnMut(I::Item) -> U, FlattenCompat<Map<I, F>, <U as IntoIterator>::IntoIter>: TrustedLen
```

Source: [`flatten.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/flatten.rs#L17).
