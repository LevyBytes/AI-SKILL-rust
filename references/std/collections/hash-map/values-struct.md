# `std::collections::hash_map::Values` struct

```rust
pub struct Values<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::hash_map::Values`. Stable since 1.0.0.

An iterator over the values of a `HashMap`.

This `struct` is created by the [`values`](hash-map-struct/values-and-into-values.md#values) method on [`HashMap`](hash-map-struct/hash-map-struct.md). See its
documentation for more.

## Example

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
]);
let iter_values = map.values();
```

## Trait implementations

```rust
impl<K, V> Clone for Values<'_, K, V>
impl<K, V> Default for Values<'_, K, V>
impl<K, V: Debug> Debug for Values<'_, K, V>
impl<'a, K, V> Iterator for Values<'a, K, V>
impl<K, V> ExactSizeIterator for Values<'_, K, V>
impl<K, V> FusedIterator for Values<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1750).
