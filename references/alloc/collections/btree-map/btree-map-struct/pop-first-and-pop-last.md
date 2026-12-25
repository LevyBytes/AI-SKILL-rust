# `BTreeMap`: removing the smallest and largest entries with `pop_first` and `pop_last`

## `pop_first`

```rust
pub fn pop_first(&mut self) -> Option<(K, V)>
where
    K: Ord,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.66.0.

Removes and returns the first element in the map.
The key of this element is the minimum key that was in the map.

### Examples

Draining elements in ascending order, while keeping a usable map each iteration.

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "a");
map.insert(2, "b");
while let Some((key, _val)) = map.pop_first() {
    assert!(map.iter().all(|(k, _v)| *k > key));
}
assert!(map.is_empty());
```

## `pop_last`

```rust
pub fn pop_last(&mut self) -> Option<(K, V)>
where
    K: Ord,
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.66.0.

Removes and returns the last element in the map.
The key of this element is the maximum key that was in the map.

### Examples

Draining elements in descending order, while keeping a usable map each iteration.

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(1, "a");
map.insert(2, "b");
while let Some((key, _val)) = map.pop_last() {
    assert!(map.iter().all(|(k, _v)| *k < key));
}
assert!(map.is_empty());
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L873).
