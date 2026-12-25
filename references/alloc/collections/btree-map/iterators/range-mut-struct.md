# `std::collections::btree_map::RangeMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct RangeMut<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::btree_map::RangeMut`, also `alloc::collections::btree_map::RangeMut`. Stable since 1.17.0.

A mutable iterator over a sub-range of entries in a `BTreeMap`.

This `struct` is created by the [`range_mut`](../btree-map-struct/range-and-range-mut.md#range_mut) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md). See its
documentation for more.

## `Default` for `RangeMut<'_, K, V>`

```rust
impl<K, V> Default for RangeMut<'_, K, V> {
    fn default() -> Self;
}
```

Stable since 1.82.0.

Creates an empty `btree_map::RangeMut`.

```rust
# use std::collections::btree_map;
let iter: btree_map::RangeMut<'_, u8, u8> = Default::default();
assert_eq!(iter.count(), 0);
```

## Trait implementations

```rust
impl<K: Debug, V: Debug> Debug for RangeMut<'_, K, V>
impl<K, V> Default for RangeMut<'_, K, V>
impl<'a, K, V> Iterator for RangeMut<'a, K, V>
impl<'a, K, V> DoubleEndedIterator for RangeMut<'a, K, V>
impl<K, V> FusedIterator for RangeMut<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L619).
