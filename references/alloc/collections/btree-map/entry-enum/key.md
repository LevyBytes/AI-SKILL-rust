# `std::collections::btree_map::Entry`: `key`

```rust
pub fn key(&self) -> &K
```

`impl<'a, K: Ord, V, A: AllocatorClone> Entry<'a, K, V, A>`. Stable since 1.10.0.

Returns a reference to this entry's key.

## Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
assert_eq!(map.entry("poneyland").key(), &"poneyland");
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L282).
