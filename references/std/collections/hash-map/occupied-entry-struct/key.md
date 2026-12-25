# `std::collections::hash_map::OccupiedEntry`: `key`

```rust
pub fn key(&self) -> &K
```

`impl<'a, K, V, A: Allocator> OccupiedEntry<'a, K, V, A>`. Stable since 1.10.0.

Gets a reference to the key in the entry.

## Examples

```rust
use std::collections::HashMap;

let mut map: HashMap<&str, u32> = HashMap::new();
map.entry("poneyland").or_insert(12);
assert_eq!(map.entry("poneyland").key(), &"poneyland");
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2761).
