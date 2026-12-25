# `std::collections::btree_map::OccupiedEntry`: deleting with `remove` and `remove_entry`

## `remove_entry`

```rust
pub fn remove_entry(self) -> (K, V)
```

`impl<'a, K: Ord, V, A: AllocatorClone> OccupiedEntry<'a, K, V, A>`. Stable since 1.12.0.

Take ownership of the key and value from the map.

### Examples

```rust
use std::collections::BTreeMap;
use std::collections::btree_map::Entry;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
map.entry("poneyland").or_insert(12);

if let Entry::Occupied(o) = map.entry("poneyland") {
    // We delete the entry from the map.
    o.remove_entry();
}

// If now try to get the value, it will panic:
// println!("{}", map["poneyland"]);
```

## `remove`

```rust
pub fn remove(self) -> V
```

`impl<'a, K: Ord, V, A: AllocatorClone> OccupiedEntry<'a, K, V, A>`. Stable since 1.0.0.

Takes the value of the entry out of the map, and returns it.

### Examples

```rust
use std::collections::BTreeMap;
use std::collections::btree_map::Entry;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
map.entry("poneyland").or_insert(12);

if let Entry::Occupied(o) = map.entry("poneyland") {
    assert_eq!(o.remove(), 12);
}
// If we try to get "poneyland"'s value, it'll panic:
// println!("{}", map["poneyland"]);
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L525).
