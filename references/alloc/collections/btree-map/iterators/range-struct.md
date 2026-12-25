# `std::collections::btree_map::Range` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Range<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::btree_map::Range`, also `alloc::collections::btree_map::Range`. Stable since 1.17.0.

An iterator over a sub-range of entries in a `BTreeMap`.

This `struct` is created by the [`range`](../btree-map-struct/range-and-range-mut.md#range) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md). See its
documentation for more.

## `Default` for `Range<'_, K, V>`

```rust
impl<K, V> Default for Range<'_, K, V> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_map::Range`.

```rust
# use std::collections::btree_map;
let iter: btree_map::Range<'_, u8, u8> = Default::default();
assert_eq!(iter.count(), 0);
```

## Trait implementations

```rust
impl<K: Debug, V: Debug> Debug for Range<'_, K, V>
impl<'a, K, V> Iterator for Range<'a, K, V>
impl<K, V> Default for Range<'_, K, V>
impl<'a, K, V> DoubleEndedIterator for Range<'a, K, V>
impl<K, V> FusedIterator for Range<'_, K, V>
impl<K, V> Clone for Range<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L600).
