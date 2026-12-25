# `std::collections::hash_map::OccupiedError` struct

```rust
#[non_exhaustive]
pub struct OccupiedError<'a, K: 'a, V: 'a, A: Allocator = Global> {
    pub entry: OccupiedEntry<'a, K, V, A>,
    pub key: K,
    pub value: V,
}
```

`std::collections::hash_map::OccupiedError`. Nightly-only: `map_try_insert`.

The error returned by [`try_insert`](hash-map-struct/insert-and-try-insert.md#try_insert) when the key already exists.

Contains the occupied entry, key, and the value that was not inserted.

## Fields

- **`entry: OccupiedEntry<'a, K, V, A>`**: The entry in the map that was already occupied.
- **`key: K`**: The key which was not inserted, because the entry was already occupied.
- **`value: V`**: The value which was not inserted, because the entry was already occupied.

## Trait implementations

```rust
impl<K: Debug, V: Debug, A: Allocator> Debug for OccupiedError<'_, K, V, A>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2020).
