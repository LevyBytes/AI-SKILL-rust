# `std::iter::Inspect` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Inspect<I, F> { /* private fields */ }
```

`std::iter::Inspect`, also `core::iter::Inspect`. Stable since 1.0.0.

An iterator that calls a function with a reference to each element before
yielding it.

This `struct` is created by the [`inspect`](../iterator-trait/adapting/inspect.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## Trait implementations

```rust
impl<I: Clone, F: Clone> Clone for Inspect<I, F>
impl<I: Debug, F> Debug for Inspect<I, F>
impl<I: Iterator, F> Iterator for Inspect<I, F> where F: FnMut(&I::Item)
impl<I: DoubleEndedIterator, F> DoubleEndedIterator for Inspect<I, F> where F: FnMut(&I::Item)
impl<I: ExactSizeIterator, F> ExactSizeIterator for Inspect<I, F> where F: FnMut(&I::Item)
impl<I: FusedIterator, F> FusedIterator for Inspect<I, F> where F: FnMut(&I::Item)
```

Source: [`inspect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/inspect.rs#L18).
