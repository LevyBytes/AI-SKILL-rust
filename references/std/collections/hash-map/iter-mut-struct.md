# `std::collections::hash_map::IterMut` struct

```rust
pub struct IterMut<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::hash_map::IterMut`. Stable since 1.0.0.

A mutable iterator over the entries of a `HashMap`.

This `struct` is created by the [`iter_mut`](hash-map-struct/iter-and-iter-mut.md#iter_mut) method on [`HashMap`](hash-map-struct/hash-map-struct.md). See its
documentation for more.

## Example

```rust
use std::collections::HashMap;

let mut map = HashMap::from([
    ("a", 1),
]);
let iter = map.iter_mut();
```

## Trait implementations

```rust
impl<K, V> Default for IterMut<'_, K, V>
impl<'a, K, V> Iterator for IterMut<'a, K, V>
impl<K, V> ExactSizeIterator for IterMut<'_, K, V>
impl<K, V> FusedIterator for IterMut<'_, K, V>
impl<K, V> Debug for IterMut<'_, K, V> where K: Debug, V: Debug
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1622).
