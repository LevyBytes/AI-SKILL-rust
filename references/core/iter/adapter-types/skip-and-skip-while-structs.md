# `Skip` and `SkipWhile`: iterators that leave out leading elements

## `Skip` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Skip<I> { /* private fields */ }
```

`std::iter::Skip`, also `core::iter::Skip`. Stable since 1.0.0.

An iterator that skips over `n` elements of `iter`.

This `struct` is created by the [`skip`](../iterator-trait/adapting/skip-and-skip-while.md#skip) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

### Trait implementations

```rust
impl<I: Clone> Clone for Skip<I>
impl<I: Debug> Debug for Skip<I>
impl<I> Iterator for Skip<I> where I: Iterator
impl<I> ExactSizeIterator for Skip<I> where I: ExactSizeIterator
impl<I> DoubleEndedIterator for Skip<I> where I: DoubleEndedIterator + ExactSizeIterator
impl<I> FusedIterator for Skip<I> where I: FusedIterator
impl<I> TrustedLen for Skip<I> where I: Iterator + TrustedRandomAccess
```

## `SkipWhile` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct SkipWhile<I, P> { /* private fields */ }
```

`std::iter::SkipWhile`, also `core::iter::SkipWhile`. Stable since 1.0.0.

An iterator that rejects elements while `predicate` returns `true`.

This `struct` is created by the [`skip_while`](../iterator-trait/adapting/skip-and-skip-while.md#skip_while) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

### Trait implementations

```rust
impl<I: Clone, P: Clone> Clone for SkipWhile<I, P>
impl<I: Debug, P> Debug for SkipWhile<I, P>
impl<I: Iterator, P> Iterator for SkipWhile<I, P> where P: FnMut(&I::Item) -> bool
impl<I, P> FusedIterator for SkipWhile<I, P> where I: FusedIterator, P: FnMut(&I::Item) -> bool
```

Source: [`skip.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/skip.rs#L21), [`skip_while.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/skip_while.rs).
