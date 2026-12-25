# `std::collections::btree_set::IntoIter` struct

```rust
pub struct IntoIter<T, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_set::IntoIter`, also `alloc::collections::btree_set::IntoIter`. Stable since 1.0.0.

An owning iterator over the items of a `BTreeSet` in ascending order.

This `struct` is created by the [`into_iter`](../btree-set-struct/iter-and-into-iterator.md) method on [`BTreeSet`](../btree-set-struct/btree-set-struct.md)
(provided by the [`IntoIterator`](../../../../core/iter/into-iterator-trait.md) trait). See its documentation for more.

## `Default` for `IntoIter<T, A>`

```rust
impl<T, A> Default for IntoIter<T, A> where A: AllocatorClone + Default {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_set::IntoIter`.

```rust
# use std::collections::btree_set;
let iter: btree_set::IntoIter<u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<T: Debug, A: Debug + AllocatorClone> Debug for IntoIter<T, A>
impl<T, A: AllocatorClone> Iterator for IntoIter<T, A>
impl<T, A: AllocatorClone> DoubleEndedIterator for IntoIter<T, A>
impl<T, A: AllocatorClone> ExactSizeIterator for IntoIter<T, A>
impl<T, A: AllocatorClone> TrustedLen for IntoIter<T, A>
impl<T, A: AllocatorClone> FusedIterator for IntoIter<T, A>
impl<T, A> Default for IntoIter<T, A> where A: AllocatorClone + Default
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L154).
