# `std::collections::btree_map::OccupiedEntry`: the value with `get`, `get_mut` and `into_mut`

## `get`

```rust
#[must_use]
pub fn get(&self) -> &V
```

`impl<'a, K: Ord, V, A: AllocatorClone> OccupiedEntry<'a, K, V, A>`. Stable since 1.0.0.

Gets a reference to the value in the entry.

### Examples

```rust
use std::collections::BTreeMap;
use std::collections::btree_map::Entry;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
map.entry("poneyland").or_insert(12);

if let Entry::Occupied(o) = map.entry("poneyland") {
    assert_eq!(o.get(), &12);
}
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut V
```

`impl<'a, K: Ord, V, A: AllocatorClone> OccupiedEntry<'a, K, V, A>`. Stable since 1.0.0.

Gets a mutable reference to the value in the entry.

If you need a reference to the `OccupiedEntry` that may outlive the
destruction of the `Entry` value, see [`into_mut`](#into_mut).

### Examples

```rust
use std::collections::BTreeMap;
use std::collections::btree_map::Entry;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
map.entry("poneyland").or_insert(12);

assert_eq!(map["poneyland"], 12);
if let Entry::Occupied(mut o) = map.entry("poneyland") {
    *o.get_mut() += 10;
    assert_eq!(*o.get(), 22);

    // We can use the same Entry multiple times.
    *o.get_mut() += 2;
}
assert_eq!(map["poneyland"], 24);
```

## `into_mut`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_mut(self) -> &'a mut V
```

`impl<'a, K: Ord, V, A: AllocatorClone> OccupiedEntry<'a, K, V, A>`. Stable since 1.0.0.

Converts the entry into a mutable reference to its value.

If you need multiple references to the `OccupiedEntry`, see [`get_mut`](#get_mut).

### Examples

```rust
use std::collections::BTreeMap;
use std::collections::btree_map::Entry;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
map.entry("poneyland").or_insert(12);

assert_eq!(map["poneyland"], 12);
if let Entry::Occupied(o) = map.entry("poneyland") {
    *o.into_mut() += 10;
}
assert_eq!(map["poneyland"], 22);
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L546).
