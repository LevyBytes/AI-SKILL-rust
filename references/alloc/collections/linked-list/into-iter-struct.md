# `std::collections::linked_list::IntoIter` struct

```rust
pub struct IntoIter<T, A: Allocator = Global> { /* private fields */ }
```

`std::collections::linked_list::IntoIter`, also `alloc::collections::linked_list::IntoIter`. Stable since 1.0.0.

An owning iterator over the elements of a `LinkedList`.

This `struct` is created by the [`into_iter`](linked-list-struct/iter-iter-mut-and-into-iterator.md) method on [`LinkedList`](linked-list-struct/linked-list-struct.md)
(provided by the [`IntoIterator`](../../../core/iter/into-iterator-trait.md) trait). See its documentation for more.

## `Default` for `IntoIter<T>`

```rust
impl<T> Default for IntoIter<T> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `linked_list::IntoIter`.

```rust
# use std::collections::linked_list;
let iter: linked_list::IntoIter<u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<T: Clone, A: Clone + Allocator> Clone for IntoIter<T, A>
impl<T: Debug, A: Allocator> Debug for IntoIter<T, A>
impl<T, A: Allocator> Iterator for IntoIter<T, A>
impl<T, A: Allocator> DoubleEndedIterator for IntoIter<T, A>
impl<T, A: Allocator> ExactSizeIterator for IntoIter<T, A>
impl<T, A: Allocator> FusedIterator for IntoIter<T, A>
impl<T, A: Allocator> TrustedLen for IntoIter<T, A>
impl<T> Default for IntoIter<T>
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L142).
