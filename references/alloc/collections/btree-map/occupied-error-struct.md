# `std::collections::btree_map::OccupiedError` struct

```rust
#[non_exhaustive]
pub struct OccupiedError<'a, K: 'a, V: 'a, A: AllocatorClone = Global> {
    pub entry: OccupiedEntry<'a, K, V, A>,
    pub key: K,
    pub value: V,
}
```

`std::collections::btree_map::OccupiedError`, also `alloc::collections::btree_map::OccupiedError`. Nightly-only: `map_try_insert`.

The error returned by [`try_insert`](btree-map-struct/insert-and-try-insert.md#try_insert) when the key already exists.

Contains the occupied entry, key, and the value that was not inserted.

## Fields

- **`entry: OccupiedEntry<'a, K, V, A>`**: The entry in the map that was already occupied.
- **`key: K`**: The key which was not inserted, because the entry was already occupied.
- **`value: V`**: The value which was not inserted, because the entry was already occupied.

## Trait implementations

```rust
impl<K: Debug + Ord, V: Debug, A: AllocatorClone> Debug for OccupiedError<'_, K, V, A>
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L103).
