# `BTreeMap`: editing the smallest and largest entries with `first_entry` and `last_entry`

## `first_entry`

```rust
pub fn first_entry(&mut self) -> Option<OccupiedEntry<'_, K, V, A>>
where
    K: Ord,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.66.0.

Returns the first entry in the map for in-place manipulation.
The key of this entry is the minimum key in the map.

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "a");
map.insert(2, "b");
if let Some(mut entry) = map.first_entry() {
    if *entry.key() > 0 {
        entry.insert("first");
    }
}
assert_eq!(*map.get(&1).unwrap(), "first");
assert_eq!(*map.get(&2).unwrap(), "b");
```

## `last_entry`

```rust
pub fn last_entry(&mut self) -> Option<OccupiedEntry<'_, K, V, A>>
where
    K: Ord,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.66.0.

Returns the last entry in the map for in-place manipulation.
The key of this entry is the maximum key in the map.

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "a");
map.insert(2, "b");
if let Some(mut entry) = map.last_entry() {
    if *entry.key() > 0 {
        entry.insert("last");
    }
}
assert_eq!(*map.get(&1).unwrap(), "a");
assert_eq!(*map.get(&2).unwrap(), "last");
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L839).
