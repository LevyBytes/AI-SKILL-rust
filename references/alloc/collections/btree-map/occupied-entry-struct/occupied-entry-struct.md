# `std::collections::btree_map::OccupiedEntry` struct

`std::collections::btree_map::OccupiedEntry`, also `alloc::collections::btree_map::OccupiedEntry`.

```rust
pub struct OccupiedEntry<'a, K, V, A: AllocatorClone = Global> { /* private fields */ }
```

Stable since 1.0.0.

A view into an occupied entry in a `BTreeMap`.
It is part of the [`Entry`](../entry-enum/entry-enum.md) enum.

## Trait implementations

```rust
impl<K: Debug + Ord, V: Debug, A: AllocatorClone> Debug for OccupiedEntry<'_, K, V, A>
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L75).
