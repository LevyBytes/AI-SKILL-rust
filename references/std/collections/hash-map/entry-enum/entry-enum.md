# `std::collections::hash_map::Entry` enum

`std::collections::hash_map::Entry`.

```rust
pub enum Entry<'a, K: 'a, V: 'a, A: Allocator = Global> {
    Occupied(OccupiedEntry<'a, K, V, A>),
    Vacant(VacantEntry<'a, K, V, A>),
}
```

Stable since 1.0.0.

A view into a single entry in a map, which may either be vacant or occupied.

This `enum` is constructed from the [`entry`](../hash-map-struct/entry.md) method on [`HashMap`](../hash-map-struct/hash-map-struct.md).

## Variants

- **`Occupied`**: An occupied entry.
- **`Vacant`**: A vacant entry.

## Trait implementations

```rust
impl<K: Debug, V: Debug> Debug for Entry<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1949).
