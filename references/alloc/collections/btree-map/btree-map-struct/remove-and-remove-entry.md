# `BTreeMap`: deleting by key with `remove` and `remove_entry`

## `remove`

```rust
pub fn remove<Q>(&mut self, key: &Q) -> Option<V>
where
    K: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0.

Removes a key from the map, returning the value at the key if the key
was previously in the map.

[Lookup by a borrowed form of the key, whose ordering must match](contains-key.md).

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "a");
assert_eq!(map.remove(&1), Some("a"));
assert_eq!(map.remove(&1), None);
```

## `remove_entry`

```rust
pub fn remove_entry<Q>(&mut self, key: &Q) -> Option<(K, V)>
where
    K: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.45.0.

Removes a key from the map, returning the stored key and value if the key
was previously in the map.

[Lookup by a borrowed form of the key, whose ordering must match](contains-key.md).

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "a");
assert_eq!(map.remove_entry(&1), Some((1, "a")));
assert_eq!(map.remove_entry(&1), None);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L1130).
