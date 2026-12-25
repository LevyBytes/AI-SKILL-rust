# `std::collections::btree_map::OccupiedEntry`: `key`

```rust
#[must_use]
pub fn key(&self) -> &K
```

`impl<'a, K: Ord, V, A: AllocatorClone> OccupiedEntry<'a, K, V, A>`. Stable since 1.10.0.

Gets a reference to the key in the entry.

## Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
map.entry("poneyland").or_insert(12);
assert_eq!(map.entry("poneyland").key(), &"poneyland");
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L496).
