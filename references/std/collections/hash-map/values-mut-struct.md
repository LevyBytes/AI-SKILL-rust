# `std::collections::hash_map::ValuesMut` struct

```rust
pub struct ValuesMut<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::hash_map::ValuesMut`. Stable since 1.10.0.

A mutable iterator over the values of a `HashMap`.

This `struct` is created by the [`values_mut`](hash-map-struct/values-mut.md) method on [`HashMap`](hash-map-struct/hash-map-struct.md). See its
documentation for more.

## Example

```rust
use std::collections::HashMap;

let mut map = HashMap::from([
    ("a", 1),
]);
let iter_values = map.values_mut();
```

## Trait implementations

```rust
impl<K, V> Default for ValuesMut<'_, K, V>
impl<'a, K, V> Iterator for ValuesMut<'a, K, V>
impl<K, V> ExactSizeIterator for ValuesMut<'_, K, V>
impl<K, V> FusedIterator for ValuesMut<'_, K, V>
impl<K, V: Debug> Debug for ValuesMut<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1862).
