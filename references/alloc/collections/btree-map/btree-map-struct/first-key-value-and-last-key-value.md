# `BTreeMap`: the smallest and largest entries with `first_key_value` and `last_key_value`

## `first_key_value`

```rust
pub fn first_key_value(&self) -> Option<(&K, &V)>
where
    K: Ord,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.66.0.

Returns the first key-value pair in the map.
The key in this pair is the minimum key in the map.

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
assert_eq!(map.first_key_value(), None);
map.insert(1, "b");
map.insert(2, "a");
assert_eq!(map.first_key_value(), Some((&1, &"b")));
```

## `last_key_value`

```rust
pub fn last_key_value(&self) -> Option<(&K, &V)>
where
    K: Ord,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.66.0.

Returns the last key-value pair in the map.
The key in this pair is the maximum key in the map.

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "b");
map.insert(2, "a");
assert_eq!(map.last_key_value(), Some((&2, &"a")));
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L811).
