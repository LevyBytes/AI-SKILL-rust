# `std::collections::btree_map::Values` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Values<'a, K, V> { /* private fields */ }
```

`std::collections::btree_map::Values`, also `alloc::collections::btree_map::Values`. Stable since 1.0.0.

An iterator over the values of a `BTreeMap`.

This `struct` is created by the [`values`](../btree-map-struct/values-values-mut-and-into-values.md#values) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md). See its
documentation for more.

## `Default` for `Values<'_, K, V>`

```rust
impl<K, V> Default for Values<'_, K, V> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_map::Values`.

```rust
# use std::collections::btree_map;
let iter: btree_map::Values<'_, u8, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<K, V: Debug> Debug for Values<'_, K, V>
impl<'a, K, V> Iterator for Values<'a, K, V>
impl<'a, K, V> DoubleEndedIterator for Values<'a, K, V>
impl<K, V> ExactSizeIterator for Values<'_, K, V>
impl<K, V> TrustedLen for Values<'_, K, V>
impl<K, V> FusedIterator for Values<'_, K, V>
impl<K, V> Clone for Values<'_, K, V>
impl<K, V> Default for Values<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L516).
