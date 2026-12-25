# `std::collections::vec_deque::Drain` struct

```rust
pub struct Drain<'a, T: 'a, A: Allocator = Global> { /* private fields */ }
```

`std::collections::vec_deque::Drain`, also `alloc::collections::vec_deque::Drain`. Stable since 1.6.0.

A draining iterator over the elements of a `VecDeque`.

This `struct` is created by the [`drain`](vec-deque-struct/removing-elements/drain.md) method on [`VecDeque`](vec-deque-struct/vec-deque-struct.md). See its
documentation for more.

## Trait implementations

```rust
impl<T: Debug, A: Allocator> Debug for Drain<'_, T, A>
impl<T: Sync, A: Allocator + Sync> Sync for Drain<'_, T, A>
impl<T: Send, A: Allocator + Send> Send for Drain<'_, T, A>
impl<T, A: Allocator> Drop for Drain<'_, T, A>
impl<T, A: Allocator> Iterator for Drain<'_, T, A>
impl<T, A: Allocator> DoubleEndedIterator for Drain<'_, T, A>
impl<T, A: Allocator> ExactSizeIterator for Drain<'_, T, A>
impl<T, A: Allocator> FusedIterator for Drain<'_, T, A>
```

Source: [`drain.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/drain.rs#L18).
