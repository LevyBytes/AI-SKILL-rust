# `hash_map::VacantEntry`: `insert` and `insert_entry`

## `insert`

```rust
pub fn insert(self, value: V) -> &'a mut V
```

`impl<'a, K: 'a, V: 'a, A: Allocator> VacantEntry<'a, K, V, A>`. Stable since 1.0.0.

Sets the value of the entry with the `VacantEntry`'s key,
and returns a mutable reference to it.

### Examples

```rust
use std::collections::HashMap;
use std::collections::hash_map::Entry;

let mut map: HashMap<&str, u32> = HashMap::new();

if let Entry::Vacant(o) = map.entry("poneyland") {
    o.insert(37);
}
assert_eq!(map["poneyland"], 37);
```

## `insert_entry`

```rust
pub fn insert_entry(self, value: V) -> OccupiedEntry<'a, K, V, A>
```

`impl<'a, K: 'a, V: 'a, A: Allocator> VacantEntry<'a, K, V, A>`. Stable since 1.83.0.

Sets the value of the entry with the `VacantEntry`'s key,
and returns an `OccupiedEntry`.

### Examples

```rust
use std::collections::HashMap;
use std::collections::hash_map::Entry;

let mut map: HashMap<&str, u32> = HashMap::new();

if let Entry::Vacant(o) = map.entry("poneyland") {
    o.insert_entry(37);
}
assert_eq!(map["poneyland"], 37);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2975).
