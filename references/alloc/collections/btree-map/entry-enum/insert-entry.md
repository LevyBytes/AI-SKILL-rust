# `std::collections::btree_map::Entry`: `insert_entry`

```rust
pub fn insert_entry(self, value: V) -> OccupiedEntry<'a, K, V, A>
```

`impl<'a, K: Ord, V, A: AllocatorClone> Entry<'a, K, V, A>`. Stable since 1.92.0.

Sets the value of the entry, and returns an `OccupiedEntry`.

## Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, String> = BTreeMap::new();
let entry = map.entry("poneyland").insert_entry("hoho".to_string());

assert_eq!(entry.key(), &"poneyland");
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L337).
