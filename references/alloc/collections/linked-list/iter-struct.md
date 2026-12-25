# `std::collections::linked_list::Iter` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Iter<'a, T: 'a> { /* private fields */ }
```

`std::collections::linked_list::Iter`, also `alloc::collections::linked_list::Iter`. Stable since 1.0.0.

An iterator over the elements of a `LinkedList`.

This `struct` is created by [`LinkedList::iter()`](linked-list-struct/iter-iter-mut-and-into-iterator.md#iter). See its
documentation for more.

## `Default` for `Iter<'_, T>`

```rust
impl<T> Default for Iter<'_, T> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `linked_list::Iter`.

```rust
# use std::collections::linked_list;
let iter: linked_list::Iter<'_, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<T: Debug> Debug for Iter<'_, T>
impl<T> Clone for Iter<'_, T>
impl<'a, T> Iterator for Iter<'a, T>
impl<'a, T> DoubleEndedIterator for Iter<'a, T>
impl<T> ExactSizeIterator for Iter<'_, T>
impl<T> FusedIterator for Iter<'_, T>
impl<T> TrustedLen for Iter<'_, T>
impl<T> Default for Iter<'_, T>
impl<T: Sync> Send for Iter<'_, T>
impl<T: Sync> Sync for Iter<'_, T>
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L74).
