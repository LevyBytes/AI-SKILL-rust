# `std::collections::btree_map::Iter` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Iter<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::btree_map::Iter`, also `alloc::collections::btree_map::Iter`. Stable since 1.0.0.

An iterator over the entries of a `BTreeMap`.

This `struct` is created by the [`iter`](../btree-map-struct/iter-iter-mut-and-into-iterator.md#iter) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md). See its
documentation for more.

## `Default` for `Iter<'a, K, V>`

```rust
impl<'a, K: 'a, V: 'a> Default for Iter<'a, K, V> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_map::Iter`.

```rust
# use std::collections::btree_map;
let iter: btree_map::Iter<'_, u8, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<K: Debug, V: Debug> Debug for Iter<'_, K, V>
impl<'a, K: 'a, V: 'a> Default for Iter<'a, K, V>
impl<'a, K: 'a, V: 'a> Iterator for Iter<'a, K, V>
impl<K, V> FusedIterator for Iter<'_, K, V>
impl<'a, K: 'a, V: 'a> DoubleEndedIterator for Iter<'a, K, V>
impl<K, V> ExactSizeIterator for Iter<'_, K, V>
impl<K, V> TrustedLen for Iter<'_, K, V>
impl<K, V> Clone for Iter<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L374).
