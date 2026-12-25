# `std::collections::linked_list::IterMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct IterMut<'a, T: 'a> { /* private fields */ }
```

`std::collections::linked_list::IterMut`, also `alloc::collections::linked_list::IterMut`. Stable since 1.0.0.

A mutable iterator over the elements of a `LinkedList`.

This `struct` is created by [`LinkedList::iter_mut()`](linked-list-struct/iter-iter-mut-and-into-iterator.md#iter_mut). See its
documentation for more.

## Trait implementations

```rust
impl<T: Debug> Debug for IterMut<'_, T>
impl<'a, T> Iterator for IterMut<'a, T>
impl<'a, T> DoubleEndedIterator for IterMut<'a, T>
impl<T> ExactSizeIterator for IterMut<'_, T>
impl<T> FusedIterator for IterMut<'_, T>
impl<T> TrustedLen for IterMut<'_, T>
impl<T> Default for IterMut<'_, T>
impl<T: Send> Send for IterMut<'_, T>
impl<T: Sync> Sync for IterMut<'_, T>
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L111).
