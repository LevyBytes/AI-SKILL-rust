# `std::collections::btree_map::Keys` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Keys<'a, K, V> { /* private fields */ }
```

`std::collections::btree_map::Keys`, also `alloc::collections::btree_map::Keys`. Stable since 1.0.0.

An iterator over the keys of a `BTreeMap`.

This `struct` is created by the [`keys`](../btree-map-struct/keys-and-into-keys.md#keys) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md). See its
documentation for more.

## `Default` for `Keys<'_, K, V>`

```rust
impl<K, V> Default for Keys<'_, K, V> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_map::Keys`.

```rust
# use std::collections::btree_map;
let iter: btree_map::Keys<'_, u8, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<K: Debug, V> Debug for Keys<'_, K, V>
impl<'a, K, V> Iterator for Keys<'a, K, V>
impl<'a, K, V> DoubleEndedIterator for Keys<'a, K, V>
impl<K, V> ExactSizeIterator for Keys<'_, K, V>
impl<K, V> TrustedLen for Keys<'_, K, V>
impl<K, V> FusedIterator for Keys<'_, K, V>
impl<K, V> Clone for Keys<'_, K, V>
impl<K, V> Default for Keys<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L497).
