# `std::collections::btree_map::VacantEntry` struct

`std::collections::btree_map::VacantEntry`, also `alloc::collections::btree_map::VacantEntry`.

```rust
pub struct VacantEntry<'a, K, V, A: AllocatorClone = Global> { /* private fields */ }
```

Stable since 1.0.0.

A view into a vacant entry in a `BTreeMap`.
It is part of the [`Entry`](../entry-enum/entry-enum.md) enum.

## Trait implementations

```rust
impl<K: Debug + Ord, V, A: AllocatorClone> Debug for VacantEntry<'_, K, V, A>
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L47).
