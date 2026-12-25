# `std::collections::btree_map::Entry` enum

`std::collections::btree_map::Entry`, also `alloc::collections::btree_map::Entry`.

```rust
pub enum Entry<'a, K: 'a, V: 'a, A: AllocatorClone = Global> {
    Vacant(VacantEntry<'a, K, V, A>),
    Occupied(OccupiedEntry<'a, K, V, A>),
}
```

Stable since 1.0.0.

A view into a single entry in a map, which may either be vacant or occupied.

This `enum` is constructed from the [`entry`](../btree-map-struct/entry.md) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md).

## Variants

- **`Vacant`**: A vacant entry.
- **`Occupied`**: An occupied entry.

## Trait implementations

```rust
impl<K: Debug + Ord, V: Debug, A: AllocatorClone> Debug for Entry<'_, K, V, A>
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L19).
