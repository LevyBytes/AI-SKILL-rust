# `std::collections::btree_map::VacantEntry`: the unused key with `key` and `into_key`

## `key`

```rust
pub fn key(&self) -> &K
```

`impl<'a, K: Ord, V, A: AllocatorClone> VacantEntry<'a, K, V, A>`. Stable since 1.10.0.

Gets a reference to the key that would be used when inserting a value
through the VacantEntry.

### Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
assert_eq!(map.entry("poneyland").key(), &"poneyland");
```

## `into_key`

```rust
pub fn into_key(self) -> K
```

`impl<'a, K: Ord, V, A: AllocatorClone> VacantEntry<'a, K, V, A>`. Stable since 1.12.0.

Take ownership of the key.

### Examples

```rust
use std::collections::BTreeMap;
use std::collections::btree_map::Entry;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();

if let Entry::Vacant(v) = map.entry("poneyland") {
    v.into_key();
}
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L384).
