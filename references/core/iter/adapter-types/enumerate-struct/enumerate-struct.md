# `std::iter::Enumerate` struct

`std::iter::Enumerate`, also `core::iter::Enumerate`.

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Enumerate<I> { /* private fields */ }
```

Stable since 1.0.0.

An iterator that yields the current count and the element during iteration.

This `struct` is created by the [`enumerate`](../../iterator-trait/adapting/enumerate.md) method on [`Iterator`](../../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## Trait implementations

```rust
impl<I: Clone> Clone for Enumerate<I>
impl<I: Debug> Debug for Enumerate<I>
impl<I> Iterator for Enumerate<I> where I: Iterator
impl<I> DoubleEndedIterator for Enumerate<I> where I: ExactSizeIterator + DoubleEndedIterator
impl<I> ExactSizeIterator for Enumerate<I> where I: ExactSizeIterator
impl<I> FusedIterator for Enumerate<I> where I: FusedIterator
impl<I> TrustedLen for Enumerate<I> where I: TrustedLen
impl<I: Default> Default for Enumerate<I>
```

Source: [`enumerate.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/enumerate.rs#L18).
