# `std::collections::btree_map::IterMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct IterMut<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::btree_map::IterMut`, also `alloc::collections::btree_map::IterMut`. Stable since 1.0.0.

A mutable iterator over the entries of a `BTreeMap`.

This `struct` is created by the [`iter_mut`](../btree-map-struct/iter-iter-mut-and-into-iterator.md#iter_mut) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md). See its
documentation for more.

## `Default` for `IterMut<'a, K, V>`

```rust
impl<'a, K: 'a, V: 'a> Default for IterMut<'a, K, V> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_map::IterMut`.

```rust
# use std::collections::btree_map;
let iter: btree_map::IterMut<'_, u8, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<K: Debug, V: Debug> Debug for IterMut<'_, K, V>
impl<'a, K: 'a, V: 'a> Default for IterMut<'a, K, V>
impl<'a, K, V> Iterator for IterMut<'a, K, V>
impl<'a, K, V> DoubleEndedIterator for IterMut<'a, K, V>
impl<K, V> ExactSizeIterator for IterMut<'_, K, V>
impl<K, V> TrustedLen for IterMut<'_, K, V>
impl<K, V> FusedIterator for IterMut<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L408).
