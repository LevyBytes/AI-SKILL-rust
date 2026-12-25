# `std::iter::ArrayChunks` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct ArrayChunks<I: Iterator, const N: usize> { /* private fields */ }
```

`std::iter::ArrayChunks`, also `core::iter::ArrayChunks`. Nightly-only: `iter_array_chunks`.

An iterator over `N` elements of the iterator at a time.

The chunks do not overlap. If `N` does not divide the length of the
iterator, then the last up to `N-1` elements will be omitted.

This `struct` is created by the [`array_chunks`](../iterator-trait/adapting/array-chunks.md)
method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its documentation for more.

## `into_remainder`

```rust
pub fn into_remainder(self) -> IntoIter<I::Item, N>
```

`impl<I, const N: usize> ArrayChunks<I, N> where I: Iterator`. Nightly-only: `iter_array_chunks`.

Returns an iterator over the remaining elements of the original iterator
that are not going to be returned by this iterator. The returned
iterator will yield at most `N-1` elements.

### Example

```rust
# // Also serves as a regression test for https://github.com/rust-lang/rust/issues/123333
# #![feature(iter_array_chunks)]
let x = [1,2,3,4,5].into_iter().array_chunks::<2>();
let mut rem = x.into_remainder();
assert_eq!(rem.next(), Some(5));
assert_eq!(rem.next(), None);
```

## Trait implementations

```rust
impl<I: Debug + Iterator, const N: usize> Debug for ArrayChunks<I, N> where I::Item: Debug
impl<I: Clone + Iterator, const N: usize> Clone for ArrayChunks<I, N> where I::Item: Clone
impl<I, const N: usize> Iterator for ArrayChunks<I, N> where I: Iterator
impl<I, const N: usize> DoubleEndedIterator for ArrayChunks<I, N> where I: DoubleEndedIterator + ExactSizeIterator
impl<I, const N: usize> FusedIterator for ArrayChunks<I, N> where I: FusedIterator
impl<I, const N: usize> ExactSizeIterator for ArrayChunks<I, N> where I: ExactSizeIterator
```

Source: [`array_chunks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/array_chunks.rs#L17).
