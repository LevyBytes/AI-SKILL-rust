# `std::collections::hash_map::Entry`: `insert_entry`

```rust
pub fn insert_entry(self, value: V) -> OccupiedEntry<'a, K, V, A>
```

`impl<'a, K, V, A: Allocator> Entry<'a, K, V, A>`. Stable since 1.83.0.

Sets the value of the entry, and returns an `OccupiedEntry`.

## Examples

```rust
use std::collections::HashMap;

let mut map: HashMap<&str, String> = HashMap::new();
let entry = map.entry("poneyland").insert_entry("hoho".to_string());

assert_eq!(entry.key(), &"poneyland");
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2710).
