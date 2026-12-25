# `Take`, `TakeWhile` and `MapWhile`: iterators that stop early

## `Take` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Take<I> { /* private fields */ }
```

`std::iter::Take`, also `core::iter::Take`. Stable since 1.0.0.

An iterator that only iterates over the first `n` iterations of `iter`.

This `struct` is created by the [`take`](../iterator-trait/adapting/take.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

### Trait implementations

```rust
impl<I: Clone> Clone for Take<I>
impl<I: Debug> Debug for Take<I>
impl<I> Iterator for Take<I> where I: Iterator
impl<I> DoubleEndedIterator for Take<I> where I: DoubleEndedIterator + ExactSizeIterator
impl<I> ExactSizeIterator for Take<I> where I: ExactSizeIterator
impl<I> FusedIterator for Take<I> where I: FusedIterator
impl<I: TrustedLen> TrustedLen for Take<I>
impl<T: Clone> DoubleEndedIterator for Take<Repeat<T>>
impl<T: Clone> ExactSizeIterator for Take<Repeat<T>>
impl<F: FnMut() -> A, A> ExactSizeIterator for Take<RepeatWith<F>>
```

## `TakeWhile` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct TakeWhile<I, P> { /* private fields */ }
```

`std::iter::TakeWhile`, also `core::iter::TakeWhile`. Stable since 1.0.0.

An iterator that only accepts elements while `predicate` returns `true`.

This `struct` is created by the [`take_while`](../iterator-trait/adapting/take-while.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

### Trait implementations

```rust
impl<I: Clone, P: Clone> Clone for TakeWhile<I, P>
impl<I: Debug, P> Debug for TakeWhile<I, P>
impl<I: Iterator, P> Iterator for TakeWhile<I, P> where P: FnMut(&I::Item) -> bool
impl<I, P> FusedIterator for TakeWhile<I, P> where I: FusedIterator, P: FnMut(&I::Item) -> bool
```

## `MapWhile` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct MapWhile<I, P> { /* private fields */ }
```

`std::iter::MapWhile`, also `core::iter::MapWhile`. Stable since 1.57.0.

An iterator that only accepts elements while `predicate` returns `Some(_)`.

This `struct` is created by the [`map_while`](../iterator-trait/adapting/map-while.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

### Trait implementations

```rust
impl<I: Clone, P: Clone> Clone for MapWhile<I, P>
impl<I: Debug, P> Debug for MapWhile<I, P>
impl<B, I: Iterator, P> Iterator for MapWhile<I, P> where P: FnMut(I::Item) -> Option<B>
```

Source: [`take.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/take.rs#L17), [`take_while.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/take_while.rs), [`map_while.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/map_while.rs).
