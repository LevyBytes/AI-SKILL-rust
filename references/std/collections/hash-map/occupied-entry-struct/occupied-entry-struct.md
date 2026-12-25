# `std::collections::hash_map::OccupiedEntry` struct

`std::collections::hash_map::OccupiedEntry`.

```rust
pub struct OccupiedEntry<'a, K: 'a, V: 'a, A: Allocator = Global> { /* private fields */ }
```

Stable since 1.0.0.

A view into an occupied entry in a `HashMap`.
It is part of the [`Entry`](../entry-enum/entry-enum.md) enum.

## Trait implementations

```rust
impl<K: Debug, V: Debug, A: Allocator> Debug for OccupiedEntry<'_, K, V, A>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1977).
