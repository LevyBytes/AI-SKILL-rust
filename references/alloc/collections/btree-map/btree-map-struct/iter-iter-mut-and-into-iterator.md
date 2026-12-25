# `BTreeMap`: iterating over entries with `iter`, `iter_mut` and `IntoIterator`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, K, V>
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0.

Gets an iterator over the entries of the map, sorted by key.

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::new();
map.insert(3, "c");
map.insert(2, "b");
map.insert(1, "a");

for (key, value) in map.iter() {
    println!("{key}: {value}");
}

let (first_key, first_value) = map.iter().next().unwrap();
assert_eq!((*first_key, *first_value), (1, "a"));
```

## `iter_mut`

```rust
pub fn iter_mut(&mut self) -> IterMut<'_, K, V>
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0.

Gets a mutable iterator over the entries of the map, sorted by key.

### Examples

```rust
use std::collections::BTreeMap;

let mut map = BTreeMap::from([
   ("a", 1),
   ("b", 2),
   ("c", 3),
]);

// add 10 to the value if the key isn't "a"
for (key, value) in map.iter_mut() {
    if key != &"a" {
        *value += 10;
    }
}
```

## `IntoIterator` for `BTreeMap<K, V, A>`

```rust
impl<K, V, A: AllocatorClone> IntoIterator for BTreeMap<K, V, A> {
    fn into_iter(self) -> IntoIter<K, V, A>;
}
```

Stable since 1.0.0.

Gets an owning iterator over the entries of the map, sorted by key.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L2710).
