# `std::iter::Filter` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Filter<I, P> { /* private fields */ }
```

`std::iter::Filter`, also `core::iter::Filter`. Stable since 1.0.0.

An iterator that filters the elements of `iter` with `predicate`.

This `struct` is created by the [`filter`](../iterator-trait/adapting/filter.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## Trait implementations

```rust
impl<I: Clone, P: Clone> Clone for Filter<I, P>
impl<I: Debug, P> Debug for Filter<I, P>
impl<I: Iterator, P> Iterator for Filter<I, P> where P: FnMut(&I::Item) -> bool
impl<I: DoubleEndedIterator, P> DoubleEndedIterator for Filter<I, P> where P: FnMut(&I::Item) -> bool
impl<I: FusedIterator, P> FusedIterator for Filter<I, P> where P: FnMut(&I::Item) -> bool
```

Source: [`filter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/filter.rs#L21).
