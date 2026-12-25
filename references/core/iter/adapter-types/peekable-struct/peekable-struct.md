# `std::iter::Peekable` struct

`std::iter::Peekable`, also `core::iter::Peekable`.

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Peekable<I: Iterator> { /* private fields */ }
```

Stable since 1.0.0.

An iterator with a `peek()` that returns an optional reference to the next
element.

This `struct` is created by the [`peekable`](../../iterator-trait/adapting/peekable.md) method on [`Iterator`](../../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## Trait implementations

```rust
impl<I: Clone + Iterator> Clone for Peekable<I> where I::Item: Clone
impl<I: Debug + Iterator> Debug for Peekable<I> where I::Item: Debug
impl<I: Iterator> Iterator for Peekable<I>
impl<I> DoubleEndedIterator for Peekable<I> where I: DoubleEndedIterator
impl<I: ExactSizeIterator> ExactSizeIterator for Peekable<I>
impl<I: FusedIterator> FusedIterator for Peekable<I>
impl<I> TrustedLen for Peekable<I> where I: TrustedLen
```

Source: [`peekable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/peekable.rs#L17).
