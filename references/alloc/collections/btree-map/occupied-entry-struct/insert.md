# `std::collections::btree_map::OccupiedEntry`: `insert`

```rust
pub fn insert(&mut self, value: V) -> V
```

`impl<'a, K: Ord, V, A: AllocatorClone> OccupiedEntry<'a, K, V, A>`. Stable since 1.0.0.

Sets the value of the entry with the `OccupiedEntry`'s key,
and returns the entry's old value.

## Examples

```rust
use std::collections::BTreeMap;
use std::collections::btree_map::Entry;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
map.entry("poneyland").or_insert(12);

if let Entry::Occupied(mut o) = map.entry("poneyland") {
    assert_eq!(o.insert(15), 12);
}
assert_eq!(map["poneyland"], 15);
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L627).
