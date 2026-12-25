# `std::collections::hash_map::VacantEntry` struct

`std::collections::hash_map::VacantEntry`.

```rust
pub struct VacantEntry<'a, K: 'a, V: 'a, A: Allocator = Global> { /* private fields */ }
```

Stable since 1.0.0.

A view into a vacant entry in a `HashMap`.
It is part of the [`Entry`](../entry-enum/entry-enum.md) enum.

## Trait implementations

```rust
impl<K: Debug, V, A: Allocator> Debug for VacantEntry<'_, K, V, A>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1999).
