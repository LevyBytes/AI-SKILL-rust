# `HashMap`: `values` and `into_values`

## `values`

```rust
pub fn values(&self) -> Values<'_, K, V>
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.0.0.

An iterator visiting all values in arbitrary order.
The iterator element type is `&'a V`.

### Examples

```rust
use std::collections::HashMap;

let map: HashMap<&str, i32> = HashMap::from([
    ("a", 1),
    ("b", 2),
    ("c", 3),
]);

let mut values: Vec<_> = map.values().copied().collect();
values.sort();

assert_eq!(values, vec![1, 2, 3]);
```

### Performance

In the current implementation, iterating over values takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

## `into_values`

```rust
pub fn into_values(self) -> IntoValues<K, V, A>
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.54.0.

Creates a consuming iterator visiting all the values in arbitrary order.
The map cannot be used after calling this.
The iterator element type is `V`.

### Examples

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
    ("b", 2),
    ("c", 3),
]);

let mut vec: Vec<i32> = map.into_values().collect();
// The `IntoValues` iterator produces values in arbitrary order, so
// the values must be sorted to test them against a sorted array.
vec.sort_unstable();
assert_eq!(vec, [1, 2, 3]);
```

### Performance

In the current implementation, iterating over values takes O(capacity) time
instead of O(len) because it internally visits empty buckets too.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L576).
