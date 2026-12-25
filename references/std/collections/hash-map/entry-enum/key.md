# `std::collections::hash_map::Entry`: `key`

```rust
pub fn key(&self) -> &K
```

`impl<'a, K, V, A: Allocator> Entry<'a, K, V, A>`. Stable since 1.10.0.

Returns a reference to this entry's key.

## Examples

```rust
use std::collections::HashMap;

let mut map: HashMap<&str, u32> = HashMap::new();
assert_eq!(map.entry("poneyland").key(), &"poneyland");
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2654).
