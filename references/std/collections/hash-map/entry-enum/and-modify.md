# `std::collections::hash_map::Entry`: `and_modify`

```rust
pub fn and_modify<F>(self, f: F) -> Self
where
    F: FnOnce(&mut V),
```

`impl<'a, K, V, A: Allocator> Entry<'a, K, V, A>`. Stable since 1.26.0.

Provides in-place mutable access to an occupied entry before any
potential inserts into the map.

## Examples

```rust
use std::collections::HashMap;

let mut map: HashMap<&str, u32> = HashMap::new();

map.entry("poneyland")
   .and_modify(|e| { *e += 1 })
   .or_insert(42);
assert_eq!(map["poneyland"], 42);

map.entry("poneyland")
   .and_modify(|e| { *e += 1 })
   .or_insert(42);
assert_eq!(map["poneyland"], 43);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2683).
