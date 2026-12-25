# `HashMap`: `remove` and `remove_entry`

## `remove`

```rust
pub fn remove<Q>(&mut self, k: &Q) -> Option<V>
where
    K: Borrow<Q>,
    Q: Hash + Eq + ?Sized,
```

`impl<K, V, S, A> HashMap<K, V, S, A> where K: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Removes a key from the map, returning the value at the key if the key
was previously in the map.

[Lookup by a borrowed form of the key, whose `Hash` and `Eq` must match](contains-key.md).

### Examples

```rust
use std::collections::HashMap;

let mut map = HashMap::new();
map.insert(1, "a");
assert_eq!(map.remove(&1), Some("a"));
assert_eq!(map.remove(&1), None);
```

## `remove_entry`

```rust
pub fn remove_entry<Q>(&mut self, k: &Q) -> Option<(K, V)>
where
    K: Borrow<Q>,
    Q: Hash + Eq + ?Sized,
```

`impl<K, V, S, A> HashMap<K, V, S, A> where K: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.27.0.

Removes a key from the map, returning the stored key and value if the
key was previously in the map.

[Lookup by a borrowed form of the key, whose `Hash` and `Eq` must match](contains-key.md).

### Examples

```rust
use std::collections::HashMap;

# fn main() {
let mut map = HashMap::new();
map.insert(1, "a");
assert_eq!(map.remove_entry(&1), Some((1, "a")));
assert_eq!(map.remove(&1), None);
# }
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1390).
