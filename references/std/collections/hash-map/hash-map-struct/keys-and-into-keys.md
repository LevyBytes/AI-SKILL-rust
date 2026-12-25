# `HashMap`: `keys` and `into_keys`

## `keys`

```rust
pub fn keys(&self) -> Keys<'_, K, V>
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.0.0.

An iterator visiting all keys in arbitrary order.
The iterator element type is `&'a K`.

### Examples

```rust
use std::collections::HashMap;

let map: HashMap<&str, i32> = HashMap::from([
    ("a", 1),
    ("b", 2),
    ("c", 3),
]);

let mut values: Vec<_> = map.keys().copied().collect();
values.sort();

assert_eq!(values, vec!["a", "b", "c"]);
```

### Performance

In the current implementation, iterating over keys takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

## `into_keys`

```rust
pub fn into_keys(self) -> IntoKeys<K, V, A>
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.54.0.

Creates a consuming iterator visiting all the keys in arbitrary order.
The map cannot be used after calling this.
The iterator element type is `K`.

### Examples

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
    ("b", 2),
    ("c", 3),
]);

let mut vec: Vec<&str> = map.into_keys().collect();
// The `IntoKeys` iterator produces keys in arbitrary order, so the
// keys must be sorted to test them against a sorted array.
vec.sort_unstable();
assert_eq!(vec, ["a", "b", "c"]);
```

### Performance

In the current implementation, iterating over keys takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L513).
