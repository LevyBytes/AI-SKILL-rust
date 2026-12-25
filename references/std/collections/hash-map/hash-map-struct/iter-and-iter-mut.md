# `HashMap`: `iter` and `iter_mut`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, K, V>
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.0.0.

An iterator visiting all key-value pairs in arbitrary order.
The iterator element type is `(&'a K, &'a V)`.

### Examples

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
    ("b", 2),
    ("c", 3),
]);

let mut count = 0;

for (_key, _val) in map.iter() {
    count += 1;
}

assert_eq!(count, 3);
```

### Performance

In the current implementation, iterating over map takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

## `iter_mut`

```rust
pub fn iter_mut(&mut self) -> IterMut<'_, K, V>
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.0.0.

An iterator visiting all key-value pairs in arbitrary order,
with mutable references to the values.
The iterator element type is `(&'a K, &'a mut V)`.

### Examples

```rust
use std::collections::HashMap;

let mut map = HashMap::from([
    ("a", 1),
    ("b", 2),
    ("c", 3),
]);

// Update all values
for (_, val) in map.iter_mut() {
    *val *= 2;
}

assert_eq!(map.get("a"), Some(&2));
assert_eq!(map.get("b"), Some(&4));
assert_eq!(map.get("c"), Some(&6));
```

### Performance

In the current implementation, iterating over map takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L675).
