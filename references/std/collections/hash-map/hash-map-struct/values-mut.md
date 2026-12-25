# `HashMap`: `values_mut`

```rust
pub fn values_mut(&mut self) -> ValuesMut<'_, K, V>
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.10.0.

An iterator visiting all values mutably in arbitrary order.
The iterator element type is `&'a mut V`.

## Examples

```rust
use std::collections::HashMap;

let mut map = HashMap::from([
    ("a", 1),
    ("b", 2),
    ("c", 3),
]);

for val in map.values_mut() {
    *val += 10;
}

assert_eq!(map.get("a"), Some(&11));
assert_eq!(map.get("b"), Some(&12));
assert_eq!(map.get("c"), Some(&13));
```

## Performance

In the current implementation, iterating over values takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L609).
