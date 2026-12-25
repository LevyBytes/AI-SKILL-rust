# `std::iter::FilterMap` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct FilterMap<I, F> { /* private fields */ }
```

`std::iter::FilterMap`, also `core::iter::FilterMap`. Stable since 1.0.0.

An iterator that uses `f` to both filter and map elements from `iter`.

This `struct` is created by the [`filter_map`](../iterator-trait/adapting/filter-map.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## Trait implementations

```rust
impl<I: Clone, F: Clone> Clone for FilterMap<I, F>
impl<I: Debug, F> Debug for FilterMap<I, F>
impl<B, I: Iterator, F> Iterator for FilterMap<I, F> where F: FnMut(I::Item) -> Option<B>
impl<B, I: DoubleEndedIterator, F> DoubleEndedIterator for FilterMap<I, F> where F: FnMut(I::Item) -> Option<B>
impl<B, I: FusedIterator, F> FusedIterator for FilterMap<I, F> where F: FnMut(I::Item) -> Option<B>
```

Source: [`filter_map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/filter_map.rs#L18).
