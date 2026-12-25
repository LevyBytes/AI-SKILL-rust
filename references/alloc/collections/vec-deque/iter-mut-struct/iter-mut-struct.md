# `std::collections::vec_deque::IterMut` struct

`std::collections::vec_deque::IterMut`, also `alloc::collections::vec_deque::IterMut`.

```rust
pub struct IterMut<'a, T: 'a> { /* private fields */ }
```

Stable since 1.0.0.

A mutable iterator over the elements of a `VecDeque`.

This `struct` is created by the [`iter_mut`](../vec-deque-struct/accessing-elements/iter-iter-mut-and-into-iterator.md#iter_mut) method on [`super::VecDeque`](../vec-deque-struct/vec-deque-struct.md). See its
documentation for more.

## Trait implementations

```rust
impl<T: Debug> Debug for IterMut<'_, T>
impl<T> Default for IterMut<'_, T>
impl<'a, T> Iterator for IterMut<'a, T>
impl<'a, T> DoubleEndedIterator for IterMut<'a, T>
impl<T> ExactSizeIterator for IterMut<'_, T>
impl<T> FusedIterator for IterMut<'_, T>
impl<T> TrustedLen for IterMut<'_, T>
```

Source: [`iter_mut.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/iter_mut.rs#L13).
