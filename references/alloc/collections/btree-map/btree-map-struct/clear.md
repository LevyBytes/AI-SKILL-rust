# `BTreeMap`: `clear`

```rust
pub fn clear(&mut self)
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0.

Clears the map, removing all elements.

## Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
a.insert(1, "a");
a.clear();
assert!(a.is_empty());
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L672).
