# `std::collections::btree_map::Entry`: `and_modify`

```rust
pub fn and_modify<F>(self, f: F) -> Self
where
    F: FnOnce(&mut V),
```

`impl<'a, K: Ord, V, A: AllocatorClone> Entry<'a, K, V, A>`. Stable since 1.26.0.

Provides in-place mutable access to an occupied entry before any
potential inserts into the map.

## Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();

map.entry("poneyland")
   .and_modify(|e| { *e += 1 })
   .or_insert(42);
assert_eq!(map["poneyland"], 42);

map.entry("poneyland")
   .and_modify(|e| { *e += 1 })
   .or_insert(42);
assert_eq!(map["poneyland"], 43);
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L310).
