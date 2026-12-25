# `std::collections::btree_map::ValuesMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct ValuesMut<'a, K, V> { /* private fields */ }
```

`std::collections::btree_map::ValuesMut`, also `alloc::collections::btree_map::ValuesMut`. Stable since 1.10.0.

A mutable iterator over the values of a `BTreeMap`.

This `struct` is created by the [`values_mut`](../btree-map-struct/values-values-mut-and-into-values.md#values_mut) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md). See its
documentation for more.

## `Default` for `ValuesMut<'_, K, V>`

```rust
impl<K, V> Default for ValuesMut<'_, K, V> {
    fn default() -> Self;
}
```

Stable since 1.82.0.

Creates an empty `btree_map::ValuesMut`.

```rust
# use std::collections::btree_map;
let iter: btree_map::ValuesMut<'_, u8, u8> = Default::default();
assert_eq!(iter.count(), 0);
```

## Trait implementations

```rust
impl<K, V: Debug> Debug for ValuesMut<'_, K, V>
impl<'a, K, V> Iterator for ValuesMut<'a, K, V>
impl<'a, K, V> DoubleEndedIterator for ValuesMut<'a, K, V>
impl<K, V> ExactSizeIterator for ValuesMut<'_, K, V>
impl<K, V> TrustedLen for ValuesMut<'_, K, V>
impl<K, V> FusedIterator for ValuesMut<'_, K, V>
impl<K, V> Default for ValuesMut<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L535).
