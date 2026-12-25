# `std::collections::btree_map::VacantEntry`: storing a value with `insert` and `insert_entry`

## `insert`

```rust
pub fn insert(self, value: V) -> &'a mut V
```

`impl<'a, K: Ord, V, A: AllocatorClone> VacantEntry<'a, K, V, A>`. Stable since 1.0.0.

Sets the value of the entry with the `VacantEntry`'s key,
and returns a mutable reference to it.

### Examples

```rust
use std::collections::BTreeMap;
use std::collections::btree_map::Entry;

let mut map: BTreeMap<&str, u32> = BTreeMap::new();

if let Entry::Vacant(o) = map.entry("poneyland") {
    o.insert(37);
}
assert_eq!(map["poneyland"], 37);
```

## `insert_entry`

```rust
pub fn insert_entry(self, value: V) -> OccupiedEntry<'a, K, V, A>
```

`impl<'a, K: Ord, V, A: AllocatorClone> VacantEntry<'a, K, V, A>`. Stable since 1.92.0.

Sets the value of the entry with the `VacantEntry`'s key,
and returns an `OccupiedEntry`.

### Examples

```rust
use std::collections::BTreeMap;
use std::collections::btree_map::Entry;

let mut map: BTreeMap<&str, u32> = BTreeMap::new();

if let Entry::Vacant(o) = map.entry("poneyland") {
    let entry = o.insert_entry(37);
    assert_eq!(entry.get(), &37);
}
assert_eq!(map["poneyland"], 37);
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L425).
