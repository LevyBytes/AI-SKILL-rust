# `std::iter::Cycle` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Cycle<I> { /* private fields */ }
```

`std::iter::Cycle`, also `core::iter::Cycle`. Stable since 1.0.0.

An iterator that repeats endlessly.

This `struct` is created by the [`cycle`](../iterator-trait/adapting/cycle.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## Trait implementations

```rust
impl<I: Clone> Clone for Cycle<I>
impl<I: Debug> Debug for Cycle<I>
impl<I> Iterator for Cycle<I> where I: Clone + Iterator
impl<I> FusedIterator for Cycle<I> where I: Clone + Iterator
```

Source: [`cycle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/cycle.rs#L15).
