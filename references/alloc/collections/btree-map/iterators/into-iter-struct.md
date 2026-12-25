# `std::collections::btree_map::IntoIter` struct

```rust
pub struct IntoIter<K, V, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_map::IntoIter`, also `alloc::collections::btree_map::IntoIter`. Stable since 1.0.0.

An owning iterator over the entries of a `BTreeMap`, sorted by key.

This `struct` is created by the [`into_iter`](../../../../core/iter/into-iterator-item-and-into-iter.md) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md)
(provided by the [`IntoIterator`](../../../../core/iter/into-iterator-trait.md) trait). See its documentation for more.

## `Default` for `IntoIter<K, V, A>`

```rust
impl<K, V, A> Default for IntoIter<K, V, A> where A: AllocatorClone + Default {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_map::IntoIter`.

```rust
# use std::collections::btree_map;
let iter: btree_map::IntoIter<u8, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<K: Debug, V: Debug, A: AllocatorClone> Debug for IntoIter<K, V, A>
impl<K, V, A> Default for IntoIter<K, V, A> where A: AllocatorClone + Default
impl<K, V, A: AllocatorClone> Drop for IntoIter<K, V, A>
impl<K, V, A: AllocatorClone> Iterator for IntoIter<K, V, A>
impl<K, V, A: AllocatorClone> DoubleEndedIterator for IntoIter<K, V, A>
impl<K, V, A: AllocatorClone> ExactSizeIterator for IntoIter<K, V, A>
impl<K, V, A: AllocatorClone> TrustedLen for IntoIter<K, V, A>
impl<K, V, A: AllocatorClone> FusedIterator for IntoIter<K, V, A>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L446).
