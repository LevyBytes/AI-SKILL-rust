# `std::collections::hash_map::OccupiedEntry`: `insert`

```rust
pub fn insert(&mut self, value: V) -> V
```

`impl<'a, K, V, A: Allocator> OccupiedEntry<'a, K, V, A>`. Stable since 1.0.0.

Sets the value of the entry, and returns the entry's old value.

## Examples

```rust
use std::collections::HashMap;
use std::collections::hash_map::Entry;

let mut map: HashMap<&str, u32> = HashMap::new();
map.entry("poneyland").or_insert(12);

if let Entry::Occupied(mut o) = map.entry("poneyland") {
    assert_eq!(o.insert(15), 12);
}

assert_eq!(map["poneyland"], 15);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2891).
