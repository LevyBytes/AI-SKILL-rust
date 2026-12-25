# `hash_map::OccupiedEntry`: `remove` and `remove_entry`

## `remove_entry`

```rust
pub fn remove_entry(self) -> (K, V)
```

`impl<'a, K, V, A: Allocator> OccupiedEntry<'a, K, V, A>`. Stable since 1.12.0.

Take the ownership of the key and value from the map.

### Examples

```rust
use std::collections::HashMap;
use std::collections::hash_map::Entry;

let mut map: HashMap<&str, u32> = HashMap::new();
map.entry("poneyland").or_insert(12);

if let Entry::Occupied(o) = map.entry("poneyland") {
    // We delete the entry from the map.
    o.remove_entry();
}

assert_eq!(map.contains_key("poneyland"), false);
```

## `remove`

```rust
pub fn remove(self) -> V
```

`impl<'a, K, V, A: Allocator> OccupiedEntry<'a, K, V, A>`. Stable since 1.0.0.

Takes the value out of the entry, and returns it.

### Examples

```rust
use std::collections::HashMap;
use std::collections::hash_map::Entry;

let mut map: HashMap<&str, u32> = HashMap::new();
map.entry("poneyland").or_insert(12);

if let Entry::Occupied(o) = map.entry("poneyland") {
    assert_eq!(o.remove(), 12);
}

assert_eq!(map.contains_key("poneyland"), false);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2785).
