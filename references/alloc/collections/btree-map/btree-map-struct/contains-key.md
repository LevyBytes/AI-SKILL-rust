# `BTreeMap`: `contains_key`

```rust
pub fn contains_key<Q>(&self, key: &Q) -> bool
where
    K: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0.

Returns `true` if the map contains a value for the specified key.

The key may be any borrowed form of the map's key type, but the ordering
on the borrowed form *must* match the ordering on the key type.

## Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "a");
assert_eq!(map.contains_key(&1), true);
assert_eq!(map.contains_key(&2), false);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L980).
