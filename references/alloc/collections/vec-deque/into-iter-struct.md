# `std::collections::vec_deque::IntoIter` struct

```rust
pub struct IntoIter<T, A: Allocator = Global> { /* private fields */ }
```

`std::collections::vec_deque::IntoIter`, also `alloc::collections::vec_deque::IntoIter`. Stable since 1.0.0.

An owning iterator over the elements of a `VecDeque`.

This `struct` is created by the [`into_iter`](vec-deque-struct/accessing-elements/iter-iter-mut-and-into-iterator.md) method on [`VecDeque`](vec-deque-struct/vec-deque-struct.md)
(provided by the [`IntoIterator`](../../../core/iter/into-iterator-trait.md) trait). See its documentation for more.

## Trait implementations

```rust
impl<T: Clone, A: Clone + Allocator> Clone for IntoIter<T, A>
impl<T: Debug, A: Allocator> Debug for IntoIter<T, A>
impl<T, A: Allocator> Iterator for IntoIter<T, A>
impl<T, A: Allocator> DoubleEndedIterator for IntoIter<T, A>
impl<T, A: Allocator> ExactSizeIterator for IntoIter<T, A>
impl<T, A: Allocator> FusedIterator for IntoIter<T, A>
impl<T, A: Allocator> TrustedLen for IntoIter<T, A>
```

Source: [`into_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/into_iter.rs#L19).
